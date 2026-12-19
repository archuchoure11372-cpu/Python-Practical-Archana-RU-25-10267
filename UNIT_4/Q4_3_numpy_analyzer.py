# Name: Archana Choure
# Roll No: RU-25-10267
# Unit: 4
# Question: 4.3

import numpy as np

np.set_printoptions(precision=2, suppress=True)
np.random.seed(42)                      # har baar same random values aayengi

# ---------- STEP 1: 1D ARRAY OF 120 VALUES ----------
data = np.random.randint(1000, 5000, size=120).astype(float)
data[[7, 45, 90]] = -1                  # 3 invalid values (negative sales) jaanbujh ke daale
print("1D array shape:", data.shape)

# ---------- STEP 2: RESHAPE ----------
sales = data.reshape(30, 4)             # 30 din x 4 stores
print("Matrix shape  :", sales.shape)

# ---------- STEP 3: INVALID VALUES KO MASKED MEDIAN SE REPLACE ----------
mask = sales < 0                                        # True jahan value invalid hai
masked = np.ma.masked_array(sales, mask=mask)           # invalid values ignore hongi
medians = np.ma.median(masked, axis=0).filled(0)        # har store ka median (valid values se)
print("\nInvalid values found:", mask.sum())
print("Store-wise medians  :", medians)
sales = np.where(mask, medians, sales)                  # broadcasting: (4,) median -> (30,4)
print("Invalid values after cleaning:", (sales < 0).sum())

# ---------- STEP 4: WEEKLY VIEW (3, 10, 4) ----------
weekly = sales.reshape(3, 10, 4)        # 3 blocks x 10 din x 4 stores
print("\nWeekly view shape:", weekly.shape)

# ---------- STEP 5: ROW-WISE / COLUMN-WISE STATISTICS ----------
print("\n--- Store-wise (column-wise, axis=0) ---")
print("Sum   :", sales.sum(axis=0))
print("Mean  :", sales.mean(axis=0))
print("Std   :", sales.std(axis=0))
print("Best day (argmax) per store:", sales.argmax(axis=0) + 1)

print("\n--- Day-wise (row-wise, axis=1) ---")
print("Daily total (first 5 days):", sales.sum(axis=1)[:5])
print("Daily mean  (first 5 days):", sales.mean(axis=1)[:5])
print("Daily std   (first 5 days):", sales.std(axis=1)[:5])
print("Best store on first 5 days:", sales.argmax(axis=1)[:5] + 1)

# ---------- STEP 6: INDEXING & SLICING ----------
print("\n--- Slicing ---")
print("Block 2 (days 11-20), all stores, first 3 days:\n", weekly[1][:3])
print("Store 3, all 30 days (first 5):", sales[:5, 2])
print("Block 1, Store 1 (10 days):", weekly[0, :, 0])
print("First 7 days, Store 1 and 2:\n", sales[:7, :2])

# ---------- STEP 7: BOOLEAN INDEXING (OUTLIERS) ----------
p90 = np.percentile(sales, 90)
outliers = sales[sales > p90]
positions = np.argwhere(sales > p90)
print(f"\n90th percentile : {p90:.2f}")
print(f"Outliers (> p90): {len(outliers)} values")
print("Outlier values  :", np.sort(outliers)[::-1][:5], "(top 5)")
print("Positions (day, store) of first 3 outliers:", (positions[:3] + 1).tolist())

# ---------- STEP 8: BROADCASTING ----------
# (a) Percentage share of each store in daily total
share = sales / sales.sum(axis=1, keepdims=True) * 100
print("\nPercentage share of stores (first 3 days):\n", share[:3])

# (b) Tax conversion: 18% GST sab values par (scalar broadcasting)
with_tax = sales * 1.18
print("Sales with 18% GST (first 3 days):\n", with_tax[:3])

# (c) Store-wise multiplier (4,) array broadcast hota hai (30,4) par
multiplier = np.array([1.00, 1.05, 0.95, 1.10])
adjusted = sales * multiplier
print("Store-wise adjusted sales (first 3 days):\n", adjusted[:3])

# (d) Normalization (z-score) har store ka
normalized = (sales - sales.mean(axis=0)) / sales.std(axis=0)
print("Normalized (first 3 days):\n", normalized[:3])
print("Normalized column means (approx 0):", normalized.mean(axis=0))