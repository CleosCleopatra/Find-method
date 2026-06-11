
def chose_method():
    print("HI")
    q1 = int(input("What is the goal? \n 1. Classifications (eg. spam vs. non-spam) \n 2. Regression (predict number eg. price) \n " \
    "3. Clustering (no labels and want to find pattern) \n 4. Dimensionality reduction \n 5. Recommendation system \n 6. Reinforcement learning (decisions over time, eg. robotics)"))
    if q1 == 1:
        q2 = input("Is interpretability very important (Yes/No)")
        if q2 == "Yes":
            q4 = input("Do you need like human readable rules (Yes/No)")
            if q4 == "Yes":
                print("Use decision tree")
            elif q4 == "No":
                q5 = input("Is the relationship approx. linear? (Yes/No)")
                if q5 == "Yes":
                    print("Use logistic regression")
                elif q5 == "No":
                    print("Use decision tree")
                else:
                    print("Error")

            else: 
                print("error")
        elif q2 == "No":
            q6 = input("Do you have less than 10 000 samples (Yes/No)?")
            if q6 == "Yes":
                q7 = input("Number of features (H for high-dimensional or l for low)")
                if q7 == "H":
                    print("Support vector machine")
                elif q7 == "l":
                    q8 = input("Is maximum accuracy more important than training speed (Yes/No)")
                    if q8 == "Yes":
                        print("Use random forest")
                    elif q8 == "No":
                        print("Use XGBoost")
            elif q6 == "No":
                q9 = input("Is the data unstructured (like images, audio or text)")
                if q9 == "Yes":
                    q10 = input("Data type? (I for images, T for text, A for audio)")
                    if q10 == "I":
                        print("Convolutional Neural Network (CNN)")
                    elif q10 == "T":
                        print("Use transformer")
                    elif q10 == "A":
                        print("Use transformer or CNN")
                elif q9 == "No":
                    print("Use XGBoost or LightGBM")
                else:
                    print("Error")
        else: 
            print("Error")
    elif q1 == 2:
        q11 = input("Need interpretability")
        if q11 == "Yes":
            q12 = input("Relationship roughly linear")
            if q12 == "Yes":
                print("Use linear regression")
            elif q12 == "No":
                q13 = input("Need explainable nonlinear model?")
                if q13 == "Yes":
                    print("Use decision tree regression")
                elif q13 == "No":
                    print("Use random forest regressor")
                else:
                    print("Error")
            else:
                print("Error")
        elif q11 == "No":
            q14 = input("Data size (l for less than 10 000 and h for more)")
            if q14 == "l":
                print("Use random forest regressor")
            elif q14 == "h":
                q15 = input("Structured tabular data")
                if q15 == "Yes":
                    print("Use XGBoost or LightGBM")
                elif q15 == "No":
                    q16 = input("I for images, T for text, Ti for tiem series")
                    if q16 == "I":
                        print("Use CNN")
                    elif q16 == "T":
                        print("Use transformer")
                    elif q16 == "Ti":
                        q17 = input("Time series forecasting? (S for simple and interpretable and C for complex patterns and lots of data)")
                        if q17 == "S":
                            print("Use ARIMA")
                        elif q17 == "C":
                            print("Use LSTM or Transformer")
                        else: 
                            print("Error")

                    else: 
                        print("Error")
                else: 
                    print("Error")
            else: 
                print("Error")
        else:
            print("error")
    elif q1 == 3: 
        q21 = input("Do you know the num of clusters")
        if q21 == "Yes":
            print("Use K means")
        elif q21 == "No":
            q22 = input("Do you need to be able to get like arbitrary cluster shapes")
            if q22 == "Yes":
                print("Use DBSCAN")
            elif q22 == "No":
                print("Use hierarchial clustering")
            else: 
                print("Error")
        else: 
            print("Error")
    elif q1 == 4: 
        q31 = input("Goal, (v for visualisation or f for feature reduction before modeling)")
        if q31 == "v":
            print("Use t-SNE or UMAP")
        elif q31 == "f":
            print("Use Principal COmponent Analysis")
        else: 
            print("Error")
    elif q1 == 5:
        q41 = input("Do you have like user-item interaction data")
        if q41 == "Yes":
            print("Use collaborative filtering")
        elif q41 == "No":
            print("Use content based filtering")
    elif q1 == 6:
        print("Use RL methods (Q-learning, DQN, PPO, etc)")

chose_method()