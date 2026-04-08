def main():
    weather = input("What's the weathe like today (sunny/rainy/cold):").lower()
    if weather== "sunny":
        recommendation = "Wear a t-shirt and sunglasses"
    elif weather == "rainy":
        recommendation = "Don't forget your umbrella and a raincoat"
    elif weather == "cold":
        recommendation = "Make sure to wear a warm coat and scarf"
    else:
        recommendation = "Sorry i dont have recommendation for this weather"
        print(recommendation)
    if __name__ == "--main--":
        main()