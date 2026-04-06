import xarray as xr
import os

# Path to original large dataset
file_path = "sst_data.nc"

# Load dataset
ds = xr.open_dataset(file_path)

print("Original shape:", ds.dims)

# Take only last 100 timesteps (reduce size)
ds_small = ds.isel(time=slice(-100, None))

print("Reduced shape:", ds_small.dims)

# Save new smaller file
ds_small.to_netcdf("small_sst.nc")

print("✅ small_sst.nc created successfully!")