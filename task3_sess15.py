3.
<p>Start D-Tale on `taxi_sample` with `dtale.show`, open its Correlations view for distance, fare, tip and total, and its Describe view for tip. Save a screenshot of the correlation heatmap as 'dtale_correlations.png' and print the D-Tale link with `d.main_url()`. Hint: `d.open_browser()` opens the tab if the link does not.</p>

                                                                                                                                        
                                                                                                                                                                                                                                                                             
                                                                                                                                                                                                                                                                             
import dtale

# Start D-Tale using taxi_sample
d = dtale.show(taxi_sample)

# Print D-Tale URL
print("D-Tale Link:", d.main_url())

# Open D-Tale in browser
d.open_browser()
