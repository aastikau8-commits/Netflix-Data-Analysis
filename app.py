model = joblib.load("house_price_model_app.pkl")

st.title("🏠 House Price Prediction App")

st.write("Enter house details below:")

overall_qual = st.number_input("Overall Quality (1-10)", 1, 10, 5)
gr_liv_area = st.number_input("Ground Living Area (sq ft)", 500, 5000, 1500)
garage_cars = st.number_input("Garage Capacity (cars)", 0, 5, 1)
total_bsmt_sf = st.number_input("Total Basement Area (sq ft)", 0, 3000, 800)
year_built = st.number_input("Year Built", 1900, 2023, 2000)

input_data = np.array([[overall_qual,
                        gr_liv_area,
                        garage_cars,
                        total_bsmt_sf,
                        year_built]])

if st.button("Predict Price"):
    prediction = model.predict(input_data)
    st.success(f"💰 Predicted House Price: ${prediction[0]:,.2f}")