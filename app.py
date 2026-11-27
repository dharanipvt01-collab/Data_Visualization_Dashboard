
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

from database import (
    initialize_database,
    save_visualization,
    get_history,
    clear_history
)

# =====================================
# 1. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Data Visualization Dashboard",
    page_icon="📊",
    layout="wide"
)

# =====================================
# 2. LOAD CSS
# =====================================

css_path = Path("assets/style.css")

if css_path.exists():
    with open(css_path, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )

# =====================================
# 3. INITIALIZE DATABASE
# =====================================

initialize_database()

# =====================================
# 4. HEADER
# =====================================

st.markdown(
    '<div class="main-title">Data Visualization Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Upload, explore, analyze and visualize your data.</div>',
    unsafe_allow_html=True
)

st.write("")

# =====================================
# 5. SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("📊 Data Analytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Dataset",
        "Visualizations",
        "Data Explorer",
        "History"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Data Visualization Dashboard")
st.sidebar.caption("Built using Python and Streamlit")

# =====================================
# 6. FILE UPLOAD
# =====================================

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx"]
)

if uploaded_file is not None:

    try:
        if uploaded_file.name.lower().endswith(".csv"):
            uploaded_df = pd.read_csv(uploaded_file)
        else:
            uploaded_df = pd.read_excel(uploaded_file)

        st.session_state["dataset"] = uploaded_df
        st.session_state["filename"] = uploaded_file.name

    except Exception as error:
        st.error(f"File upload error: {error}")

# =====================================
# 7. GET DATASET
# =====================================

df = st.session_state.get("dataset")

filename = st.session_state.get(
    "filename",
    "No dataset"
)

if df is None:

    st.info("Upload a CSV or Excel file from the sidebar.")

    st.subheader("Dashboard Features")

    col1, col2, col3 = st.columns(3)

    col1.metric("Chart Types", "4")
    col2.metric("Supported Files", "2")
    col3.metric("Database", "SQLite")

    st.stop()

if df.empty or len(df.columns) == 0:
    st.error("The uploaded dataset is empty.")
    st.stop()

# =====================================
# 8. DASHBOARD PAGE
# =====================================

if page == "Dashboard":

    st.subheader("Dashboard Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Rows", f"{len(df):,}")

    col2.metric("Total Columns", len(df.columns))

    col3.metric(
        "Missing Values",
        f"{df.isnull().sum().sum():,}"
    )

    col4.metric(
        "Duplicate Rows",
        f"{df.duplicated().sum():,}"
    )

    st.markdown("---")

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Column Data Types")

        dtype_df = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values
        })

        st.dataframe(
            dtype_df,
            use_container_width=True
        )

    with col2:

        st.subheader("Missing Values")

        missing_df = pd.DataFrame({
            "Column": df.columns,
            "Missing Values": df.isnull().sum().values
        })

        st.dataframe(
            missing_df,
            use_container_width=True
        )

# =====================================
# 9. DATASET PAGE
# =====================================

elif page == "Dataset":

    st.subheader("Dataset Information")

    st.write("File Name:", filename)

    st.write("Dataset Shape:", df.shape)

    st.subheader("Complete Dataset")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.subheader("Statistical Summary")

    st.dataframe(
        df.describe(include="all").transpose(),
        use_container_width=True
    )

    st.subheader("Column Information")

    info_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Non-Null Count": df.notnull().sum().values,
        "Missing Count": df.isnull().sum().values
    })

    st.dataframe(
        info_df,
        use_container_width=True
    )

# =====================================
# 10. VISUALIZATION PAGE
# =====================================

elif page == "Visualizations":

    st.subheader("Create Interactive Charts")

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    all_columns = df.columns.tolist()

    if not numeric_columns:

        st.warning(
            "At least one numeric column is required."
        )

    else:

        col1, col2 = st.columns(2)

        with col1:

            chart_type = st.selectbox(
                "Select Chart Type",
                [
                    "Bar Chart",
                    "Line Chart",
                    "Pie Chart",
                    "Scatter Plot"
                ]
            )

        with col2:

            x_column = st.selectbox(
                "Select X Axis / Category",
                all_columns
            )

        y_column = st.selectbox(
            "Select Y Axis / Values",
            numeric_columns
        )

        color_column = st.selectbox(
            "Select Color Group (Optional)",
            ["None"] + all_columns
        )

        if st.button(
            "Generate Visualization",
            type="primary"
        ):

            try:

                color = (
                    None
                    if color_column == "None"
                    else color_column
                )

                if chart_type == "Bar Chart":

                    fig = px.bar(
                        df,
                        x=x_column,
                        y=y_column,
                        color=color,
                        title=f"{y_column} by {x_column}"
                    )

                elif chart_type == "Line Chart":

                    fig = px.line(
                        df,
                        x=x_column,
                        y=y_column,
                        color=color,
                        markers=True,
                        title=f"{y_column} Trend"
                    )

                elif chart_type == "Pie Chart":

                    pie_df = (
                        df.groupby(x_column, dropna=False)[y_column]
                        .sum()
                        .reset_index()
                    )

                    fig = px.pie(
                        pie_df,
                        names=x_column,
                        values=y_column,
                        title=f"{y_column} Distribution"
                    )

                else:

                    if not pd.api.types.is_numeric_dtype(df[x_column]):
                        st.error(
                            "Scatter Plot requires a numeric X column."
                        )
                        st.stop()

                    fig = px.scatter(
                        df,
                        x=x_column,
                        y=y_column,
                        color=color,
                        title=f"{x_column} vs {y_column}"
                    )

                fig.update_layout(
                    template="plotly_white",
                    height=500
                )

                st.session_state["current_chart"] = fig

                st.session_state["chart_details"] = (
                    chart_type,
                    x_column,
                    y_column
                )

                st.success(
                    "Visualization generated successfully!"
                )

            except Exception as error:

                st.error(
                    f"Chart generation failed: {error}"
                )

        if "current_chart" in st.session_state:

            fig = st.session_state["current_chart"]

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.download_button(
                "Download Chart as HTML",
                data=fig.to_html(full_html=True),
                file_name="data_visualization.html",
                mime="text/html"
            )

            if st.button("Save Visualization History"):

                chart_type, x_column, y_column = (
                    st.session_state["chart_details"]
                )

                save_visualization(
                    filename,
                    chart_type,
                    x_column,
                    y_column
                )

                st.success(
                    "Visualization history saved!"
                )

# =====================================
# 11. DATA EXPLORER PAGE
# =====================================

elif page == "Data Explorer":

    st.subheader("Explore and Filter Data")

    selected_column = st.selectbox(
        "Choose a Column",
        df.columns.tolist()
    )

    values = (
        df[selected_column]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_values = st.multiselect(
        "Select Values",
        values,
        default=values
    )

    filtered_df = df[
        df[selected_column]
        .astype(str)
        .isin(selected_values)
    ]

    st.write(
        "Filtered Rows:",
        len(filtered_df)
    )

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "Download Filtered Dataset",
        data=csv_data,
        file_name="filtered_dataset.csv",
        mime="text/csv"
    )

# =====================================
# 12. HISTORY PAGE
# =====================================

elif page == "History":

    st.subheader("Visualization History")

    history = get_history()

    if history:

        history_df = pd.DataFrame(
            history,
            columns=[
                "ID",
                "Filename",
                "Chart Type",
                "X Column",
                "Y Column",
                "Created At"
            ]
        )

        st.dataframe(
            history_df,
            use_container_width=True
        )

        if st.button("Clear Visualization History"):

            clear_history()

            st.success(
                "Visualization history cleared!"
            )

            st.rerun()

    else:

        st.info(
            "No visualization history available yet."
        )

# =====================================
# 13. FOOTER
# =====================================

st.sidebar.markdown("---")
st.sidebar.caption(
    "© 2026 Data Visualization Dashboard"
)
