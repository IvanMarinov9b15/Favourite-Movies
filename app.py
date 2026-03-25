import streamlit as st

st.title("Gallery of favourite animals")

if "animals" not in st.session_state:
  st.session_satet.animals = []

st.header("Add new animal")
name = st.text_input("The name of the animal")
description = st.text_area("Description")
image_url = st.text_input("The URL of the image")

if st.button("Add"):
  if name and description and image_url:
    st.session_state.animals.append({
      "name": name,
      "description": description,
      "image": image_url
    })
    st.success(f"{name} is added!")
  else:
    st.warning("Fill all fields!")

if st.session_state.animals:
  st.header("Remove animal")
  names = []
  for a in st.session_state.animals:
    names.append(a["name"])
  remove_name = st.selectbox("Choose animal to be removed", names)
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
      st.image(animal["image"], use_column_width = True)
      st.write(animal["discription"])

else:
  st.info("The gallery is empty.Add animals!")


