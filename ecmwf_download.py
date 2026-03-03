import cdsapi

dataset = "reanalysis-era5-single-levels-monthly-means"
request = {
    "product_type": ["monthly_averaged_reanalysis"],
    "variable": ["total_precipitation"],
    "year": ["2025"],
    "month": ["10","11","12"],  # hanya sampai Agustus
    "time": ["00:00"],
    "data_format": "netcdf",
    "area": [15, 90, -15, 145],
}

c = cdsapi.Client()
c.retrieve(dataset, request, "era5_tp_2025_OND.nc")
