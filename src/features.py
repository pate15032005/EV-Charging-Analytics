import numpy as np
import pandas as pd

INVALID_USER_TOKENS = {"", "nan", "none", "null", "unknown", "0", "<na>"}

def _to_epoch_ns(s: pd.Series) -> np.ndarray:
    return (
        pd.to_datetime(s, utc=True)
        .astype("datetime64[ns, UTC]")
        .astype("int64")
        .to_numpy()
    )


def _effective_end_ns(df: pd.DataFrame, start_col: str = "Start Date UTC", end_col: str = "End Date UTC") -> np.ndarray:
    """
    Thời điểm hoàn tất nhân quả hiệu dụng (ns): đảm bảo end_eff > start_ns
    và không sớm hơn Start + total_duration_seconds để chặn rò rỉ tự khớp (j == i)
    hoặc lỗi mốc End Date UTC ghi sớm hơn thực tế.
    """
    start_ns = _to_epoch_ns(df[start_col])
    end_ns = _to_epoch_ns(df[end_col])
    if "total_duration_seconds" in df.columns:
        dur_ns = np.maximum(
            1,
            np.round(df["total_duration_seconds"].fillna(0).to_numpy(dtype=np.float64) * 1e9).astype(np.int64),
        )
        return np.maximum(end_ns, start_ns + dur_ns)
    return np.maximum(end_ns, start_ns + 1)

def _compute_group_point_in_time_stats(
    df: pd.DataFrame,
    group_col: str,
    target_col: str,
    start_col: str,
    end_col: str,
    span: int,
    valid_mask: pd.Series | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Hàm cốt lõi tính toán các thống kê lịch sử nhân quả. 
    Chỉ xét những phiên sạc ĐÃ RÚT CÁP HOÀN TẤT (End Date <= Start Date phiên hiện tại).
    Sử dụng thuật toán tìm kiếm nhị phân (np.searchsorted) để đạt tốc độ O(N log N).
    """
    n_rows = len(df)
    hist_count = np.zeros(n_rows, dtype=np.int64)
    ema_out = np.full(n_rows, np.nan, dtype=np.float64)
    last_y_out = np.full(n_rows, np.nan, dtype=np.float64)
    gap_hours_out = np.full(n_rows, np.nan, dtype=np.float64)

    if valid_mask is None:
        sub = df
        orig_indices = np.arange(n_rows, dtype=np.int64)
    else:
        mask_arr = np.asarray(valid_mask, dtype=bool)
        sub = df.loc[mask_arr]
        orig_indices = np.arange(n_rows, dtype=np.int64)[mask_arr]

    if len(sub) == 0:
        return hist_count, ema_out, last_y_out, gap_hours_out

    # Công thức tính hệ số suy giảm alpha cho EMA (Exponential Moving Average)
    alpha = 2.0 / (span + 1.0)
    one_minus_alpha = 1.0 - alpha

    start_ns_all = _to_epoch_ns(sub[start_col])
    end_ns_all = _effective_end_ns(sub, start_col=start_col, end_col=end_col)
    y_all = sub[target_col].to_numpy(dtype=np.float64)

    grouped_indices = sub.groupby(group_col, sort=False).indices

    for _, rel_idx in grouped_indices.items():
        g_start = start_ns_all[rel_idx]
        g_end = end_ns_all[rel_idx]
        g_y = y_all[rel_idx]
        g_orig = orig_indices[rel_idx]

        # Sắp xếp các phiên trong nhóm theo thời điểm kết thúc tăng dần
        end_order = np.argsort(g_end, kind="mergesort")
        end_sorted = g_end[end_order]
        y_sorted = g_y[end_order]

        # Cập nhật chuỗi EMA theo trình tự rút sạc
        m_len = len(y_sorted)
        ema_sorted = np.empty(m_len, dtype=np.float64)
        ema_sorted[0] = y_sorted[0]
        for k in range(1, m_len):
            ema_sorted[k] = alpha * y_sorted[k] + one_minus_alpha * ema_sorted[k - 1]

        # Tìm kiếm nhị phân phiên sạc hoàn tất muộn nhất thỏa mãn điều kiện nhân quả
        pos = np.searchsorted(end_sorted, g_start, side="right") - 1
        has_hist = pos >= 0

        if np.any(has_hist):
            valid_pos = pos[has_hist]
            target_idx = g_orig[has_hist]

            hist_count[target_idx] = valid_pos + 1
            ema_out[target_idx] = ema_sorted[valid_pos]
            last_y_out[target_idx] = y_sorted[valid_pos]
            # Tính thời gian khoảng nghỉ giữa 2 lần sạc (Quy đổi ns sang giờ: 3.6e12)
            gap_hours_out[target_idx] = np.maximum(
                0.0, (g_start[has_hist] - end_sorted[valid_pos]) / 3.6e12
            )

    return hist_count, ema_out, last_y_out, gap_hours_out


def compute_point_in_time_features(
    df: pd.DataFrame,
    mu_train: float,
    m_user: float = 1.0,
    m_station: float = 10.0,
    span_user: int = 10,
    span_station: int = 20,
    freeze_end_utc: pd.Timestamp | None = None,
) -> pd.DataFrame:
    """
    Hàm Wrapper trích xuất toàn bộ đặc trưng lịch sử theo cơ chế Thác nước 3 tầng:
    User EMA -> Station EMA -> Global Train Mean (mu_train).
    """
    out = df.copy()

    # ------------------ TẦNG 2: Station Prior (Lịch sử cấp Trạm) ------------------
    if freeze_end_utc is None:
        s_count, s_ema_raw, _, _ = _compute_group_point_in_time_stats(
            df=out,
            group_col="Station_Label",
            target_col="Energy (kWh)",
            start_col="Start Date UTC",
            end_col="End Date UTC",
            span=span_station,
            valid_mask=None,
        )
    else:
        s_count, s_ema_raw = _lookup_frozen_history(
            out, "Station_Label", span_station, freeze_end_utc
        )

    out["station_hist_count"] = s_count
    # Nội suy (smooth) Station EMA về giá trị toàn cục mu_train
    out["Station_EMA_Energy"] = (
        s_count * np.nan_to_num(s_ema_raw, nan=0.0) + m_station * mu_train
    ) / (s_count + m_station)

    # ------------------ TẦNG 1: User Waterfall (Lịch sử cấp User) ------------------
    user_str = out["User ID"].fillna("").astype(str).str.strip().str.lower()
    valid_user_mask = ~user_str.isin(INVALID_USER_TOKENS)

    if freeze_end_utc is None:
        u_count, u_ema_raw, u_last_y, u_gap_hours = _compute_group_point_in_time_stats(
            df=out,
            group_col="User ID",
            target_col="Energy (kWh)",
            start_col="Start Date UTC",
            end_col="End Date UTC",
            span=span_user,
            valid_mask=valid_user_mask,
        )
    else:
        u_count, u_ema_raw, u_last_y, u_gap_hours = _lookup_frozen_user_history(
            out, valid_user_mask, span_user, freeze_end_utc
        )

    out["user_hist_count"] = u_count
    # Nội suy User EMA về Station EMA
    out["Waterfall_Energy"] = (
        u_count * np.nan_to_num(u_ema_raw, nan=0.0) + m_user * out["Station_EMA_Energy"]
    ) / (u_count + m_user)

    # Tạo thêm các biến động lượng (momentum) của hành vi người dùng
    out["user_last_y"] = np.where(np.isnan(u_last_y), out["Station_EMA_Energy"], u_last_y)
    out["user_gap_hours"] = u_gap_hours
    out["user_gap_log"] = np.log1p(u_gap_hours)
    out["User_Freq_Log"] = np.log1p(u_count)
    out["is_first_session"] = (u_count == 0).astype(np.float64)

    return out


def _lookup_frozen_history(
    df: pd.DataFrame, group_col: str, span: int, freeze_end_utc: pd.Timestamp
) -> tuple[np.ndarray, np.ndarray]:
    """Hàm phụ trợ cho Ablation Study: đóng băng kho lịch sử tại một mốc cố định."""
    n_rows = len(df)
    hist_count = np.zeros(n_rows, dtype=np.int64)
    ema_out = np.full(n_rows, np.nan, dtype=np.float64)
    alpha = 2.0 / (span + 1.0)

    freeze_ns = np.int64(pd.Timestamp(freeze_end_utc).tz_localize("UTC").value if pd.Timestamp(freeze_end_utc).tzinfo is None else pd.Timestamp(freeze_end_utc).tz_convert("UTC").value)
    end_eff_all = _effective_end_ns(df, "Start Date UTC", "End Date UTC")
    pool_mask = end_eff_all <= freeze_ns
    pool = df.loc[pool_mask]
    start_ns_all = _to_epoch_ns(df["Start Date UTC"])
    end_ns_pool = end_eff_all[pool_mask]
    y_pool = pool["Energy (kWh)"].to_numpy(dtype=np.float64)

    all_groups = df.groupby(group_col, sort=False).indices
    pool_groups = pool.groupby(group_col, sort=False).indices

    for grp, all_idx in all_groups.items():
        if grp not in pool_groups:
            continue
        p_idx = pool_groups[grp]
        g_end = end_ns_pool[p_idx]
        g_y = y_pool[p_idx]
        order = np.argsort(g_end, kind="mergesort")
        end_sorted = g_end[order]
        y_sorted = g_y[order]

        ema_sorted = np.empty(len(y_sorted), dtype=np.float64)
        ema_sorted[0] = y_sorted[0]
        for k in range(1, len(y_sorted)):
            ema_sorted[k] = alpha * y_sorted[k] + (1.0 - alpha) * ema_sorted[k - 1]

        pos = np.searchsorted(end_sorted, start_ns_all[all_idx], side="right") - 1
        has_hist = pos >= 0
        if np.any(has_hist):
            hist_count[all_idx[has_hist]] = pos[has_hist] + 1
            ema_out[all_idx[has_hist]] = ema_sorted[pos[has_hist]]

    return hist_count, ema_out


def _lookup_frozen_user_history(
    df: pd.DataFrame, valid_user_mask: pd.Series, span: int, freeze_end_utc: pd.Timestamp
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Hàm phụ trợ Ablation Study cấp User."""
    n_rows = len(df)
    hist_count = np.zeros(n_rows, dtype=np.int64)
    ema_out = np.full(n_rows, np.nan, dtype=np.float64)
    last_y_out = np.full(n_rows, np.nan, dtype=np.float64)
    gap_hours_out = np.full(n_rows, np.nan, dtype=np.float64)
    alpha = 2.0 / (span + 1.0)

    freeze_ns = np.int64(pd.Timestamp(freeze_end_utc).tz_localize("UTC").value if pd.Timestamp(freeze_end_utc).tzinfo is None else pd.Timestamp(freeze_end_utc).tz_convert("UTC").value)
    valid_arr = np.asarray(valid_user_mask, dtype=bool)
    end_eff_all = _effective_end_ns(df, "Start Date UTC", "End Date UTC")
    pool_mask = valid_arr & (end_eff_all <= freeze_ns)

    sub_all = df.loc[valid_arr]
    pool = df.loc[pool_mask]

    start_ns_sub = _to_epoch_ns(sub_all["Start Date UTC"])
    orig_sub = np.arange(n_rows, dtype=np.int64)[valid_arr]
    end_ns_pool = end_eff_all[pool_mask]
    y_pool = pool["Energy (kWh)"].to_numpy(dtype=np.float64)

    sub_groups = sub_all.groupby("User ID", sort=False).indices
    pool_groups = pool.groupby("User ID", sort=False).indices

    for grp, rel_idx in sub_groups.items():
        if grp not in pool_groups:
            continue
        p_idx = pool_groups[grp]
        g_end = end_ns_pool[p_idx]
        g_y = y_pool[p_idx]
        order = np.argsort(g_end, kind="mergesort")
        end_sorted = g_end[order]
        y_sorted = g_y[order]

        ema_sorted = np.empty(len(y_sorted), dtype=np.float64)
        ema_sorted[0] = y_sorted[0]
        for k in range(1, len(y_sorted)):
            ema_sorted[k] = alpha * y_sorted[k] + (1.0 - alpha) * ema_sorted[k - 1]

        g_start = start_ns_sub[rel_idx]
        g_orig = orig_sub[rel_idx]
        pos = np.searchsorted(end_sorted, g_start, side="right") - 1
        has_hist = pos >= 0
        if np.any(has_hist):
            vp = pos[has_hist]
            t_idx = g_orig[has_hist]
            hist_count[t_idx] = vp + 1
            ema_out[t_idx] = ema_sorted[vp]
            last_y_out[t_idx] = y_sorted[vp]
            gap_hours_out[t_idx] = np.maximum(0.0, (g_start[has_hist] - end_sorted[vp]) / 3.6e12)

    return hist_count, ema_out, last_y_out, gap_hours_out


def test_no_temporal_leakage(
    df: pd.DataFrame,
    mu_train: float,
    cutoff_utc: pd.Timestamp,
    m_user: float = 1.0,
    m_station: float = 10.0,
) -> None:
    """
    Unit Test kiểm chứng bất biến thời gian: cắt bỏ toàn bộ dữ liệu sau cutoff_utc,
    tính lại đặc trưng từ đầu và đối chiếu với bản tính trên toàn bộ dữ liệu.
    """
    full_feat = compute_point_in_time_features(
        df, mu_train=mu_train, m_user=m_user, m_station=m_station
    )
    # Gây nhiễu toàn bộ nhãn của các phiên chưa hoàn tất tại cutoff_utc (kể cả đang sạc dở)
    cutoff_ns = np.int64(pd.Timestamp(cutoff_utc).tz_localize("UTC").value if pd.Timestamp(cutoff_utc).tzinfo is None else pd.Timestamp(cutoff_utc).tz_convert("UTC").value)
    end_eff_ns = _effective_end_ns(df, "Start Date UTC", "End Date UTC")

    df_masked = df.copy().reset_index(drop=True)
    df_masked.loc[end_eff_ns > cutoff_ns, "Energy (kWh)"] = 1e6
    df_trunc = df_masked[df_masked["Start Date UTC"] <= cutoff_utc].copy().reset_index(drop=True)
    trunc_feat = compute_point_in_time_features(
        df_trunc, mu_train=mu_train, m_user=m_user, m_station=m_station
    )

    full_before_cutoff = full_feat[full_feat["Start Date UTC"] <= cutoff_utc].reset_index(drop=True)
    cols_to_check = [
        "Waterfall_Energy",
        "Station_EMA_Energy",
        "user_last_y",
        "user_gap_log",
        "User_Freq_Log",
    ]
    for col in cols_to_check:
        np.testing.assert_allclose(
            full_before_cutoff[col].to_numpy(),
            trunc_feat[col].to_numpy(),
            rtol=1e-10,
            atol=1e-10,
            equal_nan=True,
            err_msg=f"Phát hiện rò rỉ thời gian ở cột {col}!",
        )
