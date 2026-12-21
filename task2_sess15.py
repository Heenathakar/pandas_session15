2.
<p>Create a Sweetviz report of `taxi_sample` with `sv.compare_intra` that compares cash trips against all other payment types, using `fare` as the target feature, and save it as 'taxi_sweetviz_cash_vs_other.html'. Hint: Use `sv.compare_intra(taxi_sample, taxi_sample['payment'] == 'cash', ['Cash', 'Other'], target_feat='fare')` and `report.show_html(filepath=..., open_browser=False)`.</p>


import sweetviz as sv

# 1. Compare cash trips against all other payment types
report = sv.compare_intra(
    taxi_sample,
    taxi_sample['payment'] == 'cash',
    ['Cash', 'Other'],
    target_feat='fare'
)

# 2. Save the Sweetviz report as HTML
report.show_html(
    filepath='taxi_sweetviz_cash_vs_other.html',
    open_browser=False
)

print("Sweetviz report saved successfully!")
