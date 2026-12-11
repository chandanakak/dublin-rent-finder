# Irish tax rates for 2026 (single person, PAYE employee)
# Update these numbers when a new Budget changes them.

# Income tax
STANDARD_RATE = 0.20
HIGHER_RATE = 0.40
STANDARD_BAND = 44000
TAX_CREDITS = 2000 + 2000   # personal credit + employee credit

# USC
USC_EXEMPT_LIMIT = 13000
USC_BANDS = [
    (12012, 0.005),         # up to €12,012 at 0.5%
    (28700, 0.02),          # up to €28,700 at 2%
    (70044, 0.03),          # up to €70,044 at 3%
    (float("inf"), 0.08),   # everything above at 8%
]

# PRSI (employee Class A, from 1 October 2026)
PRSI_RATE = 0.0435
PRSI_WEEKLY_THRESHOLD = 352

# MyFutureFund (auto-enrolment pension, years 1 to 3: 2026 to 2028)
MYFUTUREFUND_RATE = 0.015    # employee pays 1.5% of gross pay
MYFUTUREFUND_CAP = 80000     # only the first €80,000 counts
