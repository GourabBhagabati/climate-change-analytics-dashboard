# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# from sklearn.linear_model import LinearRegression
# import numpy as np

# # Page config
# st.set_page_config(page_title="Climate Dashboard", layout="wide")

# # Title
# st.title("🌍 Climate Change Visualization Dashboard")

# # Load dataset
# df = pd.read_csv("climate_change_dataset.csv")

# # Data preprocessing (basic)
# df = df.dropna()

# # Sidebar filters
# st.sidebar.header("Filters")
# countries = st.sidebar.multiselect("Select Country", df["Country"].unique(), default=df["Country"].unique())
# year_range = st.sidebar.slider("Select Year Range", int(df["Year"].min()), int(df["Year"].max()), (2000, 2024))

# filtered_df = df[(df["Country"].isin(countries)) & 
#                  (df["Year"] >= year_range[0]) & 
#                  (df["Year"] <= year_range[1])]

# # =========================
# # Time Series Visualization
# # =========================
# st.subheader("📈 Time-Series Analysis")

# var = st.selectbox("Select Variable", [
#     "Avg Temperature (°C)", 
#     "CO2 Emissions (Tons/Capita)", 
#     "Sea Level Rise (mm)"
# ])

# fig1 = px.line(filtered_df, x="Year", y=var, color="Country", markers=True)
# st.plotly_chart(fig1, use_container_width=True)

# # =========================
# # Correlation Heatmap
# # =========================
# st.subheader("🔥 Correlation Heatmap")

# corr = filtered_df.select_dtypes(include='number').corr()
# fig2 = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu')
# st.plotly_chart(fig2, use_container_width=True)

# # =========================
# # Geospatial Visualization
# # =========================
# st.subheader("🗺 Geospatial Visualization")

# fig3 = px.choropleth(filtered_df,
#                      locations="Country",
#                      locationmode="country names",
#                      color="CO2 Emissions (Tons/Capita)",
#                      hover_name="Country",
#                      animation_frame="Year",
#                      color_continuous_scale="Viridis")

# st.plotly_chart(fig3, use_container_width=True)

# # =========================
# # Animated Scatter Plot
# # =========================
# st.subheader("🎬 Animated Climate Trends")

# fig4 = px.scatter(filtered_df,
#                   x="CO2 Emissions (Tons/Capita)",
#                   y="Avg Temperature (°C)",
#                   size="Population",
#                   color="Country",
#                   animation_frame="Year",
#                   hover_name="Country")

# st.plotly_chart(fig4, use_container_width=True)

# # =========================
# # Regression Prediction
# # =========================
# st.subheader("📊 Regression-Based Prediction")

# country_select = st.selectbox("Select Country for Prediction", df["Country"].unique())

# country_df = df[df["Country"] == country_select]

# X = country_df["Year"].values.reshape(-1, 1)
# y = country_df["Avg Temperature (°C)"].values

# model = LinearRegression()
# model.fit(X, y)

# future_years = np.array(range(2025, 2031)).reshape(-1, 1)
# predictions = model.predict(future_years)

# future_df = pd.DataFrame({
#     "Year": future_years.flatten(),
#     "Predicted Temp": predictions
# })

# fig5 = go.Figure()
# fig5.add_trace(go.Scatter(x=country_df["Year"], y=country_df["Avg Temperature (°C)"],
#                          mode='lines+markers', name="Actual"))
# fig5.add_trace(go.Scatter(x=future_df["Year"], y=future_df["Predicted Temp"],
#                          mode='lines+markers', name="Predicted"))

# st.plotly_chart(fig5, use_container_width=True)

# # Footer
# st.markdown("---")
# st.markdown("Developed using Streamlit | Climate Data Dashboard")



#below is the code of the final with rainfall etc things

# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import numpy as np

# # -------------------------------
# # Page Config
# # -------------------------------
# st.set_page_config(page_title="Climate Dashboard", layout="wide")

# # -------------------------------
# # Title + Subtitle
# # -------------------------------
# st.title("🌍 Climate Change Dashboard")

# st.markdown(
#     "<p style='color:gray; font-size:16px;'>"
#     "An interactive dashboard to explore global climate trends including temperature, CO₂ emissions, and environmental changes over time."
#     "</p>",
#     unsafe_allow_html=True
# )

# st.divider()

# # -------------------------------
# # Load Data
# # -------------------------------
# df = pd.read_csv("climate_change_dataset.csv")
# df = df.dropna()

# # Ensure Year is integer
# df["Year"] = df["Year"].astype(int)

# # -------------------------------
# # Sidebar (Cleaned)
# # -------------------------------
# st.sidebar.header("Filters")

# default_countries = ["USA", "China", "India"]

# countries = st.sidebar.multiselect(
#     "Select Countries",
#     options=sorted(df["Country"].unique()),
#     default=default_countries
# )

# year_range = st.sidebar.slider(
#     "Select Year Range",
#     int(df["Year"].min()),
#     int(df["Year"].max()),
#     (2010, 2023)
# )

# filtered_df = df[
#     (df["Country"].isin(countries)) &
#     (df["Year"] >= year_range[0]) &
#     (df["Year"] <= year_range[1])
# ]

# # -------------------------------
# # KPI Metrics (Hero Section)
# # -------------------------------
# st.subheader("📊 Key Insights")

# col1, col2, col3, col4 = st.columns(4)

# # Metric 1: Avg CO2
# avg_co2 = filtered_df["CO2 Emissions (Tons/Capita)"].mean()

# # Metric 2: Highest emitting country
# highest_country = filtered_df.groupby("Country")["CO2 Emissions (Tons/Capita)"].mean().idxmax()

# # Metric 3: Avg Temperature
# avg_temp = filtered_df["Avg Temperature (°C)"].mean()

# # Metric 4: Temperature Change over time
# temp_change = (
#     filtered_df.sort_values("Year")
#     .groupby("Country")["Avg Temperature (°C)"]
#     .apply(lambda x: x.iloc[-1] - x.iloc[0])
#     .mean()
# )

# col1.metric("Avg CO₂ Emissions", f"{avg_co2:.2f} tons")
# col2.metric("Highest Emitter", highest_country)
# col3.metric("Avg Temperature", f"{avg_temp:.2f} °C")
# col4.metric("Temp Change", f"{temp_change:.2f} °C")

# st.divider()

# # -------------------------------
# # Time Series Chart
# # -------------------------------
# st.subheader("📈 Climate Trends Over Time")

# variable = st.selectbox(
#     "Select Variable",
#     [
#         "Avg Temperature (°C)",
#         "CO2 Emissions (Tons/Capita)",
#         "Sea Level Rise (mm)"
#     ]
# )

# fig = px.line(
#     filtered_df,
#     x="Year",
#     y=variable,
#     color="Country",
#     markers=True,
#     color_discrete_sequence=px.colors.qualitative.Set2
# )

# # Improve line thickness
# fig.update_traces(line=dict(width=3))

# # Fix X-axis (IMPORTANT FIX)
# fig.update_xaxes(
#     tickmode="linear",
#     dtick=1,
#     tickformat="d"
# )

# fig.update_layout(
#     template="plotly_dark",
#     hovermode="x unified"
# )

# st.plotly_chart(fig, use_container_width=True)

# st.divider()

# # -------------------------------
# # Correlation Heatmap
# # -------------------------------
# st.subheader("🔥 Correlation Heatmap")

# corr = filtered_df.select_dtypes(include='number').corr()

# fig2 = px.imshow(
#     corr,
#     text_auto=True,
#     color_continuous_scale="RdBu"
# )

# fig2.update_layout(template="plotly_dark")

# st.plotly_chart(fig2, use_container_width=True)

# st.divider()

# # -------------------------------
# # Geospatial Map
# # -------------------------------
# st.subheader("🗺 Global CO₂ Emissions Map")

# fig3 = px.choropleth(
#     filtered_df,
#     locations="Country",
#     locationmode="country names",
#     color="CO2 Emissions (Tons/Capita)",
#     hover_name="Country",
#     animation_frame="Year",
#     color_continuous_scale="Viridis"
# )

# fig3.update_layout(template="plotly_dark")

# st.plotly_chart(fig3, use_container_width=True)

# st.divider()

# # -------------------------------
# # Footer
# # -------------------------------
# st.markdown(
#     "<center style='color:gray;'>Developed using Streamlit • Climate Analytics Project</center>",
#     unsafe_allow_html=True
# )


#below is the final code ig with rainfall and other things, yes this is final!!!!!!!

# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import numpy as np

# # -------------------------------
# # Page Config
# # -------------------------------
# st.set_page_config(page_title="Climate Dashboard", layout="wide")

# # -------------------------------
# # Title + Subtitle
# # -------------------------------
# st.title("🌍 Climate Change Dashboard")

# st.markdown(
#     "<p style='color:gray; font-size:16px;'>"
#     "Explore climate trends, environmental indicators, and extreme weather patterns through interactive visualizations."
#     "</p>",
#     unsafe_allow_html=True
# )

# st.divider()

# # -------------------------------
# # Load Data
# # -------------------------------
# df = pd.read_csv("climate_change_dataset.csv")

# # Robust NaN handling (IMPORTANT)
# df = df.fillna(method="ffill")  # forward fill missing values
# df = df.dropna()  # final cleanup

# df["Year"] = df["Year"].astype(int)

# # -------------------------------
# # Sidebar Filters
# # -------------------------------
# st.sidebar.header("Filters")

# default_countries = ["USA", "China", "India"]

# countries = st.sidebar.multiselect(
#     "Select Countries",
#     options=sorted(df["Country"].unique()),
#     default=default_countries
# )

# year_range = st.sidebar.slider(
#     "Select Year Range",
#     int(df["Year"].min()),
#     int(df["Year"].max()),
#     (2010, 2023)
# )

# filtered_df = df[
#     (df["Country"].isin(countries)) &
#     (df["Year"] >= year_range[0]) &
#     (df["Year"] <= year_range[1])
# ]

# # -------------------------------
# # Variable Options
# # -------------------------------
# variables = [
#     "Avg Temperature (°C)",
#     "CO2 Emissions (Tons/Capita)",
#     "Sea Level Rise (mm)",
#     "Rainfall (mm)",
#     "Renewable Energy (%)",
#     "Forest Area (%)"
# ]

# # Default selected variable
# selected_var = st.selectbox("Select Variable for Analysis", variables)

# # -------------------------------
# # KPI Metrics (Dynamic)
# # -------------------------------
# st.subheader("📊 Key Insights")

# col1, col2, col3, col4 = st.columns(4)

# avg_value = filtered_df[selected_var].mean()
# max_country = filtered_df.groupby("Country")[selected_var].mean().idxmax()

# total_extreme = filtered_df["Extreme Weather Events"].sum()
# avg_renewable = filtered_df["Renewable Energy (%)"].mean()

# col1.metric(f"Avg {selected_var}", f"{avg_value:.2f}")
# col2.metric("Top Country", max_country)
# col3.metric("Total Extreme Events", int(total_extreme))
# col4.metric("Avg Renewable Energy", f"{avg_renewable:.2f}%")

# st.divider()

# # -------------------------------
# # Tabs
# # -------------------------------
# tab1, tab2, tab3 = st.tabs([
#     "📈 Time-Series Trends",
#     "🔥 Correlation Analysis",
#     "🌪 Extreme Weather & Demographics"
# ])

# # ==============================
# # TAB 1: Time-Series
# # ==============================
# with tab1:
#     st.subheader("Climate Trends Over Time")

#     fig = px.line(
#         filtered_df,
#         x="Year",
#         y=selected_var,
#         color="Country",
#         markers=True,
#         color_discrete_sequence=px.colors.qualitative.Set2
#     )

#     fig.update_traces(line=dict(width=3))

#     fig.update_xaxes(
#         tickmode="linear",
#         dtick=1,
#         tickformat="d"
#     )

#     fig.update_layout(
#         template="plotly_dark",
#         hovermode="x unified",
#         yaxis_title=selected_var
#     )

#     st.plotly_chart(fig, use_container_width=True)

# # ==============================
# # TAB 2: Correlation Heatmap
# # ==============================
# with tab2:
#     st.subheader("Correlation Between Variables")

#     corr = filtered_df.select_dtypes(include='number').corr()

#     fig2 = px.imshow(
#         corr,
#         text_auto=True,
#         color_continuous_scale="RdBu"
#     )

#     fig2.update_layout(template="plotly_dark")

#     st.plotly_chart(fig2, use_container_width=True)

# # ==============================
# # TAB 3: Extreme Weather + Bubble Chart
# # ==============================
# with tab3:
#     st.subheader("Extreme Weather vs Population Impact")

#     bubble_size = st.selectbox(
#         "Bubble Size Based On",
#         ["Population", "Forest Area (%)"]
#     )

#     fig3 = px.scatter(
#         filtered_df,
#         x="Year",
#         y="Extreme Weather Events",
#         size=bubble_size,
#         color="Country",
#         hover_name="Country",
#         size_max=60,
#         animation_frame="Year"
#     )

#     fig3.update_layout(
#         template="plotly_dark",
#         yaxis_title="Extreme Weather Events"
#     )

#     st.plotly_chart(fig3, use_container_width=True)

# # -------------------------------
# # Footer
# # -------------------------------
# st.divider()
# st.markdown(
#     "<center style='color:gray;'>Developed using Streamlit • Climate Analytics Project</center>",
#     unsafe_allow_html=True
# )



#below is the more final ( claude code)

# import streamlit as st
# import pandas as pd
# import plotly.express as px
# import numpy as np

# # -------------------------------
# # Page Config
# # -------------------------------
# st.set_page_config(page_title="Climate Dashboard", layout="wide")

# # -------------------------------
# # Title + Subtitle
# # -------------------------------
# st.title("🌍 Climate Change Dashboard")

# st.markdown(
#     "<p style='color:gray; font-size:16px;'>"
#     "Explore climate trends, environmental indicators, and extreme weather patterns through interactive visualizations."
#     "</p>",
#     unsafe_allow_html=True
# )

# st.divider()

# # -------------------------------
# # Load Data
# # -------------------------------
# df = pd.read_csv("climate_change_dataset.csv")

# # Robust NaN handling
# df = df.ffill()   # forward fill missing values
# df = df.dropna()  # final cleanup

# df["Year"] = df["Year"].astype(int)

# # -------------------------------
# # Sidebar Filters
# # -------------------------------
# st.sidebar.header("Filters")

# default_countries = ["USA", "China", "India"]

# countries = st.sidebar.multiselect(
#     "Select Countries",
#     options=sorted(df["Country"].unique()),
#     default=default_countries
# )

# year_range = st.sidebar.slider(
#     "Select Year Range",
#     int(df["Year"].min()),
#     int(df["Year"].max()),
#     (2010, 2023)
# )

# filtered_df = df[
#     (df["Country"].isin(countries)) &
#     (df["Year"] >= year_range[0]) &
#     (df["Year"] <= year_range[1])
# ]

# # -------------------------------
# # Variable Options
# # -------------------------------
# variables = [
#     "Avg Temperature (°C)",
#     "CO2 Emissions (Tons/Capita)",
#     "Sea Level Rise (mm)",
#     "Rainfall (mm)",
#     "Renewable Energy (%)",
#     "Forest Area (%)"
# ]

# selected_var = st.selectbox("Select Variable for Analysis", variables)

# # -------------------------------
# # KPI Metrics (Dynamic)
# # -------------------------------
# st.subheader("📊 Key Insights")

# col1, col2, col3, col4 = st.columns(4)

# avg_value = filtered_df[selected_var].mean()
# max_country = filtered_df.groupby("Country")[selected_var].mean().idxmax()

# total_extreme = filtered_df["Extreme Weather Events"].sum()
# avg_renewable = filtered_df["Renewable Energy (%)"].mean()

# col1.metric(f"Avg {selected_var}", f"{avg_value:.2f}")
# col2.metric("Top Country", max_country)
# col3.metric("Total Extreme Events", int(total_extreme))
# col4.metric("Avg Renewable Energy", f"{avg_renewable:.2f}%")

# st.divider()

# # -------------------------------
# # Tabs
# # -------------------------------
# tab1, tab2, tab3 = st.tabs([
#     "📈 Time-Series Trends",
#     "🔥 Correlation Analysis",
#     "🌪 Extreme Weather & Demographics"
# ])

# # ==============================
# # TAB 1: Time-Series (Updated)
# # ==============================
# with tab1:
#     st.subheader("Climate Trends Over Time")

#     # Country limit warning
#     # For a clean, readable chart, 2–4 countries is ideal.
#     # More than 4 lines creates a "spaghetti" effect that hurts legibility.
#     if len(countries) == 0:
#         st.warning("Please select at least one country from the sidebar.")
#         st.stop()
#     elif len(countries) > 4:
#         st.warning(
#             f"⚠️ You have selected **{len(countries)} countries**. "
#             "For a clean, professional chart, please select **2–4 countries** maximum. "
#             "Too many lines reduce readability significantly."
#         )

#     # Sort data by Year (prevents crossing/spaghetti artefacts)
#     plot_df = filtered_df.sort_values("Year")

#     # High-contrast, colourblind-friendly palette (max 4 lines)
#     CLEAN_PALETTE = ["#2166AC", "#D6604D", "#4DAC26", "#8856A7"]

#     # Build figure
#     fig = px.line(
#         plot_df,
#         x="Year",
#         y=selected_var,
#         color="Country",
#         markers=True,
#         color_discrete_sequence=CLEAN_PALETTE,
#     )

#     # Line & marker styling
#     fig.update_traces(
#         line=dict(width=2.5),
#         marker=dict(size=6, symbol="circle"),
#         hovertemplate="<b>%{fullData.name}</b><br>Year: %{x}<br>"
#                       + selected_var
#                       + ": %{y:.2f}<extra></extra>",
#     )

#     # Layout: clean, minimal, professional
#     fig.update_layout(
#         template="plotly_white",
#         plot_bgcolor="white",
#         paper_bgcolor="white",
#         font=dict(family="Inter, Arial, sans-serif", size=13, color="#333333"),
#         margin=dict(t=40, b=100, l=60, r=20),
#         hovermode="x unified",

#         # Legend: horizontal, bottom-centre, outside plot area
#         legend=dict(
#             orientation="h",
#             yanchor="top",
#             y=-0.22,
#             xanchor="center",
#             x=0.5,
#             title_text="",
#             font=dict(size=12),
#             bgcolor="rgba(0,0,0,0)",
#             borderwidth=0,
#         ),

#         # X-axis
#         xaxis=dict(
#             title=dict(text="Year", font=dict(size=13, color="#555555")),
#             tickmode="linear",
#             dtick=1,
#             tickformat="d",
#             showgrid=False,         # remove vertical gridlines
#             zeroline=False,
#             linecolor="#CCCCCC",
#             linewidth=1,
#             ticks="outside",
#             tickcolor="#CCCCCC",
#             tickfont=dict(size=12),
#         ),

#         # Y-axis
#         yaxis=dict(
#             title=dict(text=selected_var, font=dict(size=13, color="#555555")),
#             showgrid=True,          # keep horizontal gridlines
#             gridcolor="#EEEEEE",    # light grey, subtle
#             gridwidth=1,
#             zeroline=False,
#             linecolor="rgba(0,0,0,0)",
#             ticks="",
#             tickfont=dict(size=12),
#         ),
#     )

#     # Remove chart border spines
#     fig.update_xaxes(showline=True,  mirror=False)
#     fig.update_yaxes(showline=False, mirror=False)

#     st.plotly_chart(fig, use_container_width=True)

# # ==============================
# # TAB 2: Correlation Heatmap
# # ==============================
# with tab2:
#     st.subheader("Correlation Between Variables")

#     corr = filtered_df.select_dtypes(include='number').corr()

#     fig2 = px.imshow(
#         corr,
#         text_auto=True,
#         color_continuous_scale="RdBu"
#     )

#     fig2.update_layout(template="plotly_dark")

#     st.plotly_chart(fig2, use_container_width=True)

# # ==============================
# # TAB 3: Extreme Weather + Bubble Chart
# # ==============================
# with tab3:
#     st.subheader("Extreme Weather vs Population Impact")

#     bubble_size = st.selectbox(
#         "Bubble Size Based On",
#         ["Population", "Forest Area (%)"]
#     )

#     fig3 = px.scatter(
#         filtered_df,
#         x="Year",
#         y="Extreme Weather Events",
#         size=bubble_size,
#         color="Country",
#         hover_name="Country",
#         size_max=60,
#         animation_frame="Year"
#     )

#     fig3.update_layout(
#         template="plotly_dark",
#         yaxis_title="Extreme Weather Events"
#     )

#     st.plotly_chart(fig3, use_container_width=True)

# # -------------------------------
# # Footer
# # -------------------------------
# st.divider()
# st.markdown(
#     "<center style='color:gray;'>Developed using Streamlit • Climate Analytics Project</center>",
#     unsafe_allow_html=True
# )


#below is the updated tab3 
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="Climate Dashboard", layout="wide")

# -------------------------------
# Title + Subtitle
# -------------------------------
st.title("🌍 Climate Change Dashboard")

st.markdown(
    "<p style='color:gray; font-size:16px;'>"
    "Explore climate trends, environmental indicators, and extreme weather patterns through interactive visualizations."
    "</p>",
    unsafe_allow_html=True
)

st.divider()

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv("climate_change_dataset.csv")

# Robust NaN handling
df = df.ffill()   # forward fill missing values
df = df.dropna()  # final cleanup

df["Year"] = df["Year"].astype(int)

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filters")

default_countries = ["USA", "China", "India"]

countries = st.sidebar.multiselect(
    "Select Countries",
    options=sorted(df["Country"].unique()),
    default=default_countries
)

year_range = st.sidebar.slider(
    "Select Year Range",
    int(df["Year"].min()),
    int(df["Year"].max()),
    (2010, 2023)
)

filtered_df = df[
    (df["Country"].isin(countries)) &
    (df["Year"] >= year_range[0]) &
    (df["Year"] <= year_range[1])
]

# -------------------------------
# Variable Options
# -------------------------------
variables = [
    "Avg Temperature (°C)",
    "CO2 Emissions (Tons/Capita)",
    "Sea Level Rise (mm)",
    "Rainfall (mm)",
    "Renewable Energy (%)",
    "Forest Area (%)"
]

selected_var = st.selectbox("Select Variable for Analysis", variables)

# -------------------------------
# KPI Metrics (Dynamic)
# -------------------------------
st.subheader("📊 Key Insights")

col1, col2, col3, col4 = st.columns(4)

avg_value = filtered_df[selected_var].mean()
max_country = filtered_df.groupby("Country")[selected_var].mean().idxmax()
total_extreme = filtered_df["Extreme Weather Events"].sum()
avg_renewable = filtered_df["Renewable Energy (%)"].mean()

col1.metric(f"Avg {selected_var}", f"{avg_value:.2f}")
col2.metric("Top Country", max_country)
col3.metric("Total Extreme Events", int(total_extreme))
col4.metric("Avg Renewable Energy", f"{avg_renewable:.2f}%")

st.divider()

# -------------------------------
# Tabs
# -------------------------------
tab1, tab2, tab3 = st.tabs([
    "📈 Time-Series Trends",
    "🔥 Correlation Analysis",
    "🌪 Extreme Weather & Demographics"
])

# ==============================
# TAB 1: Time-Series (Updated)
# ==============================
with tab1:
    st.subheader("Climate Trends Over Time")

    # Country limit warning
    if len(countries) == 0:
        st.warning("Please select at least one country from the sidebar.")
        st.stop()
    elif len(countries) > 4:
        st.warning(
            f"⚠️ You have selected **{len(countries)} countries**. "
            "For a clean, professional chart, please select **2–4 countries** maximum. "
            "Too many lines reduce readability significantly."
        )

    # Sort data by Year (prevents crossing/spaghetti artefacts)
    plot_df = filtered_df.sort_values("Year")

    # High-contrast, colourblind-friendly palette
    CLEAN_PALETTE = ["#5DBB63", "#D2691E", "#4A90D9", "#C471ED"]

    fig = px.line(
        plot_df,
        x="Year",
        y=selected_var,
        color="Country",
        markers=False,
        color_discrete_sequence=CLEAN_PALETTE,
    )

    fig.update_traces(
        line=dict(width=2.5),
        hovertemplate="<b>%{fullData.name}</b><br>Year: %{x}<br>"
                      + selected_var
                      + ": %{y:.2f}<extra></extra>",
    )

    fig.update_layout(
        template="plotly_dark",
        plot_bgcolor="#1e1e1e",
        paper_bgcolor="#1e1e1e",
        font=dict(family="Arial, sans-serif", size=13, color="#dddddd"),
        margin=dict(t=50, b=100, l=60, r=20),
        hovermode="x unified",

        title=dict(
            text="Line graph",
            x=0.5,
            xanchor="center",
            font=dict(size=16, color="#ffffff"),
        ),

        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.22,
            xanchor="center",
            x=0.5,
            title_text="",
            font=dict(size=12, color="#dddddd"),
            bgcolor="rgba(0,0,0,0)",
            borderwidth=0,
        ),

        xaxis=dict(
            title=dict(text="Year", font=dict(size=13)),
            tickmode="linear",
            dtick=1,
            tickformat="d",
            showgrid=False,
            zeroline=False,
            linecolor="#555555",
            linewidth=1,
            ticks="outside",
            tickcolor="#555555",
            tickfont=dict(size=12, color="#bbbbbb"),
        ),

        yaxis=dict(
            title=dict(text=selected_var, font=dict(size=13, color="#aaaaaa")),
            showgrid=True,
            gridcolor="#333333",
            gridwidth=1,
            zeroline=True,
            zerolinecolor="#555555",
            zerolinewidth=1,
            rangemode="tozero",
            linecolor="rgba(0,0,0,0)",
            ticks="",
            tickfont=dict(size=12, color="#bbbbbb"),
        ),
    )

    fig.update_xaxes(showline=True,  mirror=False)
    fig.update_yaxes(showline=False, mirror=False)

    st.plotly_chart(fig, use_container_width=True)

# ==============================
# TAB 2: Correlation Heatmap
# ==============================
with tab2:
    st.subheader("Correlation Between Variables")

    corr = filtered_df.select_dtypes(include='number').corr()

    fig2 = px.imshow(
        corr,
        text_auto=True,
        color_continuous_scale="RdBu"
    )

    fig2.update_layout(template="plotly_dark")

    st.plotly_chart(fig2, use_container_width=True)

# ==============================
# TAB 3: Extreme Weather & Demographics (Rebuilt)
# ==============================
with tab3:
    st.subheader("Extreme Weather & Demographics")

    subtab1, subtab2 = st.tabs([
        "🌳 Forest Area vs Extreme Weather",
        "👥 Population vs Extreme Weather"
    ])

    # ── Sub-tab 1: Forest Area vs Extreme Weather ──────────────────────────────
    with subtab1:
        st.markdown(
            "Each point is one country-year. "
            "A downward trend suggests countries with more forest cover "
            "experience fewer extreme weather events."
        )

        if len(filtered_df) == 0:
            st.warning("No data available for the selected filters.")
        else:
            fig_forest = px.scatter(
                filtered_df,
                x="Forest Area (%)",
                y="Extreme Weather Events",
                color="Country",
                size="Extreme Weather Events",
                size_max=30,
                hover_name="Country",
                hover_data={"Year": True, "Forest Area (%)": ":.1f"},
                color_discrete_sequence=["#5DBB63", "#D2691E", "#4A90D9", "#C471ED"],
                trendline="ols",
                trendline_scope="overall",
            )

            fig_forest.update_traces(
                marker=dict(opacity=0.75, line=dict(width=0.5, color="white")),
                selector=dict(mode="markers"),
            )

            fig_forest.update_layout(
                template="plotly_dark",
                plot_bgcolor="#1e1e1e",
                paper_bgcolor="#1e1e1e",
                font=dict(family="Arial, sans-serif", size=13, color="#dddddd"),
                margin=dict(t=40, b=80, l=60, r=20),
                hovermode="closest",

                legend=dict(
                    orientation="h",
                    yanchor="top",
                    y=-0.18,
                    xanchor="center",
                    x=0.5,
                    title_text="",
                    bgcolor="rgba(0,0,0,0)",
                    borderwidth=0,
                ),

                xaxis=dict(
                    title="Forest Area (%)",
                    showgrid=False,
                    zeroline=False,
                    linecolor="#555555",
                    tickfont=dict(size=12, color="#bbbbbb"),
                ),

                yaxis=dict(
                    title="Extreme Weather Events",
                    showgrid=True,
                    gridcolor="#333333",
                    zeroline=True,
                    zerolinecolor="#555555",
                    rangemode="tozero",
                    tickfont=dict(size=12, color="#bbbbbb"),
                ),
            )

            st.plotly_chart(fig_forest, use_container_width=True)

    # ── Sub-tab 2: Population vs Extreme Weather (dual-axis) ───────────────────
    with subtab2:
        st.markdown(
            "Solid lines show extreme weather events (left axis). "
            "Dotted lines of the same colour show population (right axis). "
            "Same country = same colour."
        )

        if len(filtered_df) == 0:
            st.warning("No data available for the selected filters.")
        else:
            pop_df = filtered_df.sort_values("Year")
            colors = ["#5DBB63", "#D2691E", "#4A90D9", "#C471ED"]

            fig_pop = make_subplots(specs=[[{"secondary_y": True}]])

            for i, country in enumerate(countries[:4]):
                cdf = pop_df[pop_df["Country"] == country]
                c = colors[i % len(colors)]

                # Extreme Weather Events — solid line, left axis
                fig_pop.add_trace(
                    go.Scatter(
                        x=cdf["Year"],
                        y=cdf["Extreme Weather Events"],
                        name=f"{country} – Events",
                        line=dict(color=c, width=2.5),
                        mode="lines+markers",
                        marker=dict(size=5),
                        hovertemplate=(
                            f"<b>{country}</b><br>"
                            "Year: %{x}<br>"
                            "Events: %{y}<extra></extra>"
                        ),
                    ),
                    secondary_y=False,
                )

                # Population — dotted line, right axis
                fig_pop.add_trace(
                    go.Scatter(
                        x=cdf["Year"],
                        y=cdf["Population"],
                        name=f"{country} – Population",
                        line=dict(color=c, width=1.5, dash="dot"),
                        mode="lines",
                        opacity=0.55,
                        hovertemplate=(
                            f"<b>{country}</b><br>"
                            "Year: %{x}<br>"
                            "Pop: %{y:,.0f}<extra></extra>"
                        ),
                    ),
                    secondary_y=True,
                )

            fig_pop.update_layout(
                template="plotly_dark",
                plot_bgcolor="#1e1e1e",
                paper_bgcolor="#1e1e1e",
                font=dict(family="Arial, sans-serif", size=13, color="#dddddd"),
                margin=dict(t=40, b=110, l=60, r=60),
                hovermode="x unified",

                legend=dict(
                    orientation="h",
                    yanchor="top",
                    y=-0.25,
                    xanchor="center",
                    x=0.5,
                    title_text="",
                    font=dict(size=11),
                    bgcolor="rgba(0,0,0,0)",
                    borderwidth=0,
                ),
            )

            fig_pop.update_xaxes(
                title_text="Year",
                tickmode="linear",
                dtick=1,
                tickformat="d",
                showgrid=False,
                zeroline=False,
                linecolor="#555555",
                tickfont=dict(size=12, color="#bbbbbb"),
            )

            fig_pop.update_yaxes(
                title_text="Extreme Weather Events",
                secondary_y=False,
                showgrid=True,
                gridcolor="#333333",
                zeroline=True,
                zerolinecolor="#555555",
                rangemode="tozero",
                tickfont=dict(size=12, color="#bbbbbb"),
            )

            fig_pop.update_yaxes(
                title_text="Population",
                secondary_y=True,
                showgrid=False,
                tickfont=dict(size=12, color="#bbbbbb"),
            )

            st.plotly_chart(fig_pop, use_container_width=True)

# -------------------------------
# Footer
# -------------------------------
st.divider()
st.markdown(
    "<center style='color:gray;'>Developed using Streamlit • Climate Analytics Project</center>",
    unsafe_allow_html=True
)