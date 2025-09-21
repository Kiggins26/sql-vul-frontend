import streamlit as st
import pandas as pd
import requests
import re

st.title("Publication Fetcher")

# Input box for number of items
num_items = st.number_input("Enter number of items to fetch:", min_value=1, value=5)

if st.button("Fetch Items"):
    try:
        API_URL = f"https://test-api-with-sql-injection-vul-production.up.railway.app/get_stuff?num_of_rows={num_items}"
        response = requests.get(API_URL)
        response.raise_for_status()

        # Get raw text
        raw_text = response.text.strip()

        # Remove surrounding quotes if present
        if (raw_text.startswith('"') and raw_text.endswith('"')) or (raw_text.startswith("'") and raw_text.endswith("'")):
            raw_text = raw_text[1:-1]

        # Convert literal "\n" into real newlines
        raw_text = raw_text.replace("\\n", "\n")

        # Extract actual values using regex
        # This will find anything inside quotes: 'pub_1' or "pub_1"
        items = re.findall(r"['\"]([^'\"]+)['\"]", raw_text)

        # Fallback: split lines and clean if regex fails
        if not items:
            lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
            items = [line.strip("(),'\" ") for line in lines]

        # Convert to DataFrame
        df = pd.DataFrame({"Publication ID": items})

        # Display table
        st.write("### Results")
        st.dataframe(df)

    except Exception as e:
        st.error(f"Error fetching data: {e}")

