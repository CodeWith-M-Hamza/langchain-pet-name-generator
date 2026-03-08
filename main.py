import langchain_helper as lch
import streamlit as st 

st.title("Pet name generator")

# Get animal type
animal_type = st.sidebar.selectbox("Select the type of animal", ['dog', 'cat', 'cow', 'rabbit'])

# Get number of names
num_names = st.sidebar.slider("Select the number of names to generate", 1, 10, 5)

# ISSUE 1 FIXED: Don't pre-select color from dropdown
# Remove this line - it conflicts with the text_area below
# animal_color=st.sidebar.selectbox("Select the color of the animal",['black','white','brown','gray'])

# ISSUE 2 FIXED: Consolidate repeated code using a single condition
animal_color = st.sidebar.text_input(
    label=f'Enter the color of the {animal_type}', 
    max_chars=20
)

# ISSUE 3 FIXED: Check if animal_color is not empty (text_input returns "" when empty)
if animal_color and animal_color.strip():  # .strip() removes whitespace
    response = lch.generate_pet_name(animal_type, num_names, animal_color)
    st.write(response)
else:
    st.info("Please enter a color to generate pet names")