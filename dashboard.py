import streamlit as st
import pandas as pd
import plotly.express as px

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Global Unemployment Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)
# =========================================================
# AUTHOR
# =========================================================
st.markdown("""
<div style="
    text-align:right;
    color:gray;
    font-size:15px;
    margin-bottom:8px;
">
Prepared by: <b>Yasmine Kate Bolivar</b>
</div>
""", unsafe_allow_html=True)
# =========================================================
# HERO BANNER
# =========================================================
st.markdown("""
<div style="
background-image:url('https://images.unsplash.com/photo-1526778548025-fa2f459cd5c1');
background-size:cover;
background-position:center;
padding:80px;
border-radius:20px;
position:relative;
margin-bottom:20px;
">

<div style="
background-color:rgba(0,0,0,0.55);
padding:30px;
border-radius:15px;
">

<h1 style="
color:white;
text-align:center;
font-size:42px;
">
What Factors Influence Unemployment Across Countries?
</h1>

<h3 style="
color:#E5E7EB;
text-align:center;
">
A Data-Driven Exploration of SDG 8:
Decent Work and Economic Growth
</h3>

</div>

</div>
""", unsafe_allow_html=True)
# =========================================================
# LOAD DATA
# =========================================================
df = pd.read_csv("SDG8_final_dataset.csv")

df['Year'] = df['Year'].astype(int)

# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.title("📊 Dashboard Filters")

selected_year = st.sidebar.slider(
    "Select Year",
    int(df['Year'].min()),
    int(df['Year'].max()),
    int(df['Year'].max())
)

selected_countries = st.sidebar.multiselect(
    "Select Countries",
    sorted(df['Country'].unique())
)

# =========================================================
# FILTER DATA
# =========================================================
filtered_df = df[df['Year'] == selected_year]

if selected_countries:
    filtered_df = filtered_df[
        filtered_df['Country'].isin(selected_countries)
    ]


# =========================================================
# KPI OVERVIEW
# =========================================================
st.markdown(f"""
<h3 style="
color:#E7A265;
font-weight:700;
">
Mean Key Performance Indicators for {selected_year}
</h3>
""", unsafe_allow_html=True)

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    with st.container(border=True):
        st.metric(
            "Unemployment",
            f"{filtered_df['Unemployment'].mean():.2f}%"
        )

with kpi2:
    with st.container(border=True):
        st.metric(
            "Inflation",
            f"{filtered_df['Inflation'].mean():.2f}%"
        )

with kpi3:
    with st.container(border=True):
        st.metric(
            "Labor Participation",
            f"{filtered_df['Labor'].mean():.2f}%"
        )

with kpi4:
    with st.container(border=True):
        st.metric(
            "Education",
            f"{filtered_df['Education'].mean():.2f}%"
        )

# =========================================================
# KEY INDICATORS BY COUNTRY
# =========================================================
st.markdown("---")

st.markdown(f"""
<h3 style="
color:#E0D7C7;
font-weight:700;
">
Key Indicators by Country ({selected_year})
</h3>
""", unsafe_allow_html=True)

country_metrics = filtered_df.groupby('Country')[
    ['Unemployment', 'Inflation', 'Labor', 'Education']
].mean().reset_index()

st.dataframe(
    country_metrics,
    use_container_width=True
)

# =========================================================
# GLOBAL TREND
# =========================================================
st.markdown("---")

st.markdown("""
<h3 style="
color:#535BF6;
font-weight:700;
">
Unemployment Trend Over Time
</h3>
""", unsafe_allow_html=True)

trend = df.groupby('Year')['Unemployment'].mean().reset_index()

fig_trend = px.line(
    trend,
    x='Year',
    y='Unemployment',
    markers=True,
    template='plotly_dark'
)

fig_trend.update_traces(
    line=dict(width=4)
)

fig_trend.update_layout(
    height=500,
    xaxis_title="Year",
    yaxis_title="Average Unemployment Rate",
    hovermode="x unified"
)

st.plotly_chart(fig_trend, use_container_width=True)

# =========================================================
# GLOBAL MAP
# =========================================================
st.markdown("---")

st.markdown(f"""
<h3 style="
color:#B1DEC1;
font-weight:700;
">
Global Unemployment Distribution ({selected_year})
</h3>
""", unsafe_allow_html=True)


fig_map = px.scatter_geo(
    filtered_df,
    locations="Country",
    locationmode="country names",
    hover_name="Country",
    size="Unemployment",
    color="Unemployment",
    color_continuous_scale="Turbo",
    projection="equirectangular",
    template="plotly_dark"
)

fig_map.update_layout(
    height=500,
    geo=dict(
        showcountries=True,
        countrycolor="gray",
        showland=True,
        landcolor="rgb(30,30,30)",
        showocean=True,
        oceancolor="lightblue"
    ),
    margin=dict(l=0, r=0, t=30, b=0)
)

st.plotly_chart(fig_map, use_container_width=True)

# =========================================================
# COMPARISON BAR CHART
# =========================================================
st.markdown("---")

st.markdown(f"""
<h3 style="
color:#E0AA78;
font-weight:700;
">
Top 10 Countries with Highest Unemployment ({selected_year})
</h3>
""", unsafe_allow_html=True)

top10 = filtered_df.sort_values(
    by='Unemployment',
    ascending=False
).head(10)

fig_bar = px.bar(
    top10,
    x='Country',
    y='Unemployment',
    color='Country',
    template='plotly_dark'
)

fig_bar.update_layout(
    height=500,
    xaxis_title="Country",
    yaxis_title="Unemployment Rate",
    legend_title="Country"
)

st.plotly_chart(fig_bar, use_container_width=True)

# =========================================================
# DRIVER ANALYSIS
# =========================================================
st.markdown("---")
st.markdown("""
<h3 style="
color:#FFE15E;
font-weight:700;
">
Driver Analysis
</h3>
""", unsafe_allow_html=True)

# =========================================================
# TOP ROW
# =========================================================

col1, col2 = st.columns(2)

# ---------------------------------------------------------
# LABOR VS UNEMPLOYMENT
# ---------------------------------------------------------
with col1:

    fig_lab = px.scatter(
        filtered_df,
        x='Labor',
        y='Unemployment',
        color='Unemployment',
        color_continuous_scale='Viridis',
        hover_name='Country',
        trendline='ols',
        template='plotly_dark'
    )

    fig_lab.update_layout(
        title="Labor Participation vs Unemployment",
        height=550,
        coloraxis_colorbar_title="Unemployment"
    )

    st.plotly_chart(fig_lab, use_container_width=True)

# ---------------------------------------------------------
# EDUCATION VS UNEMPLOYMENT
# ---------------------------------------------------------
with col2:

    fig_edu = px.scatter(
        filtered_df,
        x='Education',
        y='Unemployment',
        color='Unemployment',
        color_continuous_scale='Turbo',
        hover_name='Country',
        trendline='ols',
        template='plotly_dark'
    )

    fig_edu.update_layout(
        title="Education vs Unemployment",
        height=550,
        coloraxis_colorbar_title="Unemployment"
    )

    st.plotly_chart(fig_edu, use_container_width=True)

# =========================================================
# SECOND ROW
# =========================================================

fig_inf = px.scatter(
    filtered_df,
    x='Inflation',
    y='Unemployment',
    color='Unemployment',
    color_continuous_scale='Plasma',
    hover_name='Country',
    trendline='ols',
    template='plotly_dark'
)

fig_inf.update_layout(
    title="Inflation vs Unemployment",
    height=550,
    coloraxis_colorbar_title="Unemployment"
)

st.plotly_chart(fig_inf, use_container_width=True)

# =========================================================
# MULTI-VARIABLE VIEW
# =========================================================
st.markdown("---")
st.markdown("""
<h3 style="
color:#E17A70;
font-weight:700;
">
Multi-variable View
</h3>
""", unsafe_allow_html=True)

multi_df = filtered_df.groupby('Country').mean(
    numeric_only=True
).reset_index()

# Convert negative inflation values to positive
multi_df['Inflation_Size'] = multi_df['Inflation'].abs()

fig_multi = px.scatter(
    multi_df,
    x='Labor',
    y='Unemployment',
    size='Inflation_Size',
    color='Unemployment',
    color_continuous_scale='Turbo',
    hover_name='Country',
    template='plotly_dark'
)

fig_multi.update_traces(
    hovertemplate=
    "<b>%{hovertext}</b><br>" +
    "Labor: %{x:.4g}<br>" +
    "Unemployment: %{y:.4g}<br>" +
    "Inflation Size: %{marker.size:.4g}<br>" +
    "<extra></extra>"
)

fig_multi.update_layout(
    title="Labor Participation, Inflation, and Unemployment",
    height=650,
    xaxis_title="Labor Participation",
    yaxis_title="Unemployment Rate",
    coloraxis_colorbar_title="Unemployment",
    xaxis_tickformat="~f",
    yaxis_tickformat="~f"
)

st.plotly_chart(fig_multi, use_container_width=True)

# ---------------------------------------------------------
# INSIGHT
# ---------------------------------------------------------
st.markdown("""
<div style="
background-color: rgba(59,130,246,0.15);
padding:20px;
border-radius:10px;
border-left:5px solid #3B82F6;
">

<h4 style="
color:#60A5FA;
margin-top:0;
margin-bottom:10px;
">
💡 Insight
</h4>

<p style="
color:white;
font-size:16px;
line-height:1.6;
margin-bottom:0;
">
Unemployment rates vary across countries and are influenced by multiple economic and social factors. Higher labor participation is generally associated with lower unemployment, while education and inflation also contribute to labor market performance.</p>

</div>
""", unsafe_allow_html=True)