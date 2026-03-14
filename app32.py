import streamlit as st
import pandas as pd

st.title("📐 Layout Techniques")

# === COLUMNS ===
st.header("1. Columns")
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Column 1")
    st.write("Content here")
    st.button("Button 1")

with col2:
    st.subheader("Column 2")
    st.write("More content")
    st.button("Button 2")

with col3:
    st.subheader("Column 3")
    st.write("Even more")
    st.button("Button 3")

st.markdown("---")

# === UNEQUAL COLUMNS ===
st.header("2. Unequal Columns (2:1 ratio)")
big_col, small_col, small_col2 = st.columns([2, 1,1])

with big_col:
    st.write("This column is 2x wider")
    st.info("Perfect for maps on the left, controls on the right!")

with small_col:
    st.write("Smaller column")
    st.write("For sidebars")
with small_col2:
    st.write("Smaller column")
    st.write("For sidebars")
st.markdown("---")

# === EXPANDERS ===
st.header("3. Expanders (Collapsible Sections)")

with st.expander("📖 Click to see instructions"):
    st.write("""
    This is hidden by default!
    
    Perfect for:
    - Help documentation
    - Advanced settings
    - Detailed statistics
    """)

with st.expander("🔍 Data Details"):
    df = pd.DataFrame({'A': [1,2,3], 'B': [4,5,6]})
    st.dataframe(df)

st.markdown("---")

# === CONTAINERS ===
st.header("4. Containers")

container = st.container()
container.write("This is inside a container")
container.write("You can add multiple elements")

# You can even write to it later!
st.write("This is outside the container")
container.write("But we can still add to the container!")

st.markdown("---")

# === TABS ===
st.header("5. Tabs")

tab1, tab2, tab3 = st.tabs(["📍 Points", "📏 Lines", "📐 Polygons"])

with tab1:
    st.write("Point layer controls here")
    st.slider("Point size:", 1, 20, 5)

with tab2:
    st.write("Line layer controls here")
    st.slider("Line width:", 1, 10, 2)

with tab3:
    st.write("Polygon layer controls here")
    st.slider("Opacity:", 0.0, 1.0, 0.5)