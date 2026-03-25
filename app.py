import streamlit as st

st.title("Favorite Animals Gallery")

if "animals" not in st.session_state:
    st.session_state.animals = []

st.header("Add a new animal")
name = st.text_input("Animal name")
description = st.text_area("Description")
image_url = st.text_input("Image URL")

if st.button("Add"):
    if name and description and image_url:
        st.session_state.animals.append({
            "name": name,
            "description": description,
            "image": image_url
        })
        st.success(f"{name} has been added!")
    else:
        st.warning("Please fill in all fields!")

if st.session_state.animals:
    st.header("Remove an animal")
    
    names = []
    for a in st.session_state.animals:
        names.append(a["name"])
        
    remove_name = st.selectbox("Select an animal to remove", names)
    
    if st.button("Remove"):
        for a in st.session_state.animals:
            if a["name"] == remove_name:
                st.session_state.animals.remove(a)
                break
        
        st.success(f"{remove_name} has been removed!")

st.header("Gallery")
if st.session_state.animals:
    cols = st.columns(3)
    for idx, animal in enumerate(st.session_state.animals):
        with cols[idx % 3]:
            st.subheader(animal["name"])
            st.image(animal["image"], use_column_width=True)
            st.write(animal["description"])
else:
    st.info("The gallery is empty. Add some animals!")
