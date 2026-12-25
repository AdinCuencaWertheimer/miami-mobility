# Publication draft

Repository name: miami-mobility

Description: An offline Miami departure planner, road bottleneck explorer and time-ordered benchmark of traffic forecasting models.

Topics: python, transportation, miami, data-visualization, time-series, geospatial, scikit-learn, xgboost

## LinkedIn

When would leaving two hours later actually save driving time in Miami?

I built Miami Mobility to explore that question. The app compares departure times, maps ten bottlenecks and shows how historical traffic patterns vary across the week.

The most surprising result was how hard it was to beat last year's numbers. Across 1,657 Miami-Dade site and roadway pairs, repeating the prior annual count beat Ridge, Random Forest and XGBoost on mean absolute error.

This is a historical planning experiment. It does not predict live road conditions. I used AI assistance during development, with traffic data from TomTom International BV and FDOT, a published SIS inventory and precipitation estimates from Open-Meteo.

## Portfolio card

~~~html
<article class="project">
  <div>
    <h3>Miami Mobility</h3>
    <p class="description">An interactive Miami departure planner and bottleneck map. Compared three machine learning models with historical traffic baselines across 1,657 site and roadway pairs.</p>
    <div class="tags"><span class="tag">Python</span><span class="tag">XGBoost</span><span class="tag">Time series</span><span class="tag">SVG</span></div>
    <div class="links"><a href="miami-mobility/index.html">Explore Miami Mobility ↗</a></div>
  </div>
  <div class="media spotify-media"><img src="miami-mobility/preview.png" alt="Miami Mobility driving time planner and road map"></div>
</article>
~~~

Place the static release files in the portfolio's miami-mobility folder before using the card.
