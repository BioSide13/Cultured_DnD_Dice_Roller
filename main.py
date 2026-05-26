import random as rnd
import streamlit as st

# Game Logic

def rng(maxi):
    return rnd.randint(1, maxi)

def roll(adv, maxi, num):
    a = []
    
    if adv == 1: #adv
        for i in range(2):
            b = rng(maxi)
            a.append(b)
        return a, max(a)
    elif adv == 2: # disadv
        for i in range(2):
            b = rng(maxi)
            a.append(b)
        return a, min(a)
    else: # normal
        for i in range(num):
            b = rng(maxi)
            a.append(b)
        return a, sum(a)


# UI

st.set_page_config(page_title = "Cultured Dice ROller", page_icon = "🎲")
st.title("CULTURED DICE ROLLING")

maximum = st.selectbox("Select Maximum Value", [4, 6, 8, 10, 12, 20, 100], index = 5)
adv_type = st.selectbox("Advantage?", ["No", "Advantage", "Disadvantage"])

if adv_type != "No":
    num_dice = 2
    st.info("Advantage/Disadvantage will automatically roll 2 dice.")
else:
    num_dice = st.number_input("Number of Dice", min_value=1, max_value=100, value=1, step=1)

modifier = st.number_input("Modifier", value=0, step=1)

st.markdown("---")

if st.button("Roll Your Dice", use_container_width = True):
    convert_adv = {
        "No" : 0,
        "Advantage" : 1,
        "Disadvantage" : 2}
    
    adv = convert_adv[adv_type]

    ind_rolls, raw = roll(adv, maximum, num_dice)
    result = raw + modifier

    st.subheader(f'Total Result = {result}')

    st.text(f'Advantage:  {adv_type}')
    st.text(f'Individual Rolls:  {ind_rolls}')
    st.text(f'Modifier:  {modifier}')

