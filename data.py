import pandas as pd

COLS = [
    "hcpcs",                          # 1
    "mod",                            # 2
    "description",                    # 3
    "status_code",                    # 4
    "not_used_for_medicare",          # 5
    "work_rvu",                       # 6
    "nonfac_pe_rvu",                  # 7
    "nonfac_na_indicator",            # 8
    "fac_pe_rvu",                     # 9
    "fac_na_indicator",               # 10
    "mp_rvu",                         # 11
    "nonfac_total",                   # 12  <- your office-setting price driver
    "fac_total",                      # 13  <- hospital-setting price driver
    "pctc_ind",                       # 14
    "glob_days",                      # 15
    "pre_op",                         # 16
    "intra_op",                       # 17
    "post_op",                        # 18
    "mult_proc",                      # 19
    "bilat_surg",                     # 20
    "asst_surg",                      # 21
    "co_surg",                        # 22
    "team_surg",                      # 23
    "pric_ind",                       # 24
    "endo_base",                      # 25
    "conv_factor",                    # 26  <- multiply total by this
    "phys_supervision_diagnostic",    # 27
    "calculation_flag",               # 28
    "diagnostic_imaging_family_ind",  # 29
    "nonfac_pe_used_for_opps",        # 30
    "fac_pe_used_for_opps",           # 31
    "mp_used_for_opps",               # 32
] 


def get_dataset(filepath="C:\\Users\\Hamza\\Downloads\\rvu26ar_1\\PPRRVU2026_Jan_nonQPP.csv"): 
    df = pd.read_csv(
        filepath,
        skiprows=10, 
        header=None, 
        names=COLS, 
        dtype=str
        )

    # print(df.head())
    # print(df.dtypes)
    # print(df[df['hcpcs'].astype(str) == "99213"][['status_code', 'nonfac_total']])
    # print(df.loc[df.hcpcs=="99213", ["nonfac_total", "status_code"]])
    # print(df[df["status_code"] == "A"])


    df_status_A = df[df["status_code"] == "A"]
    # df_status_A.loc[df_status_A.status_code == cpt_code]
    return df_status_A
