import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("adult.data.csv")

    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race_count = df['race'].value_counts()

    # What is the average age of men?
    men=df[df['sex']=="Male"]
    average_age_men = round(men['age'].mean(),1)

    # What is the percentage of people who have a Bachelor's degree?
    total_count = len(df)
    bachelor_count = len(df[df['education'] == 'Bachelors'])

    percentage_bachelors = round((bachelor_count / total_count) * 100,1)
    

    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?
    
    advanced_education = ['Bachelors', 'Masters', 'Doctorate']
    higher_education = df[df['education'].isin(advanced_education)]
    adv_edu_salary = higher_education[higher_education['salary'] == '>50K']
    # percentage with salary >50K
    higher_education_rich = round((len(adv_edu_salary) / len(higher_education)) * 100,1)
    # What percentage of people without advanced education make more than 50K?

    # with and without `Bachelors`, `Masters`, or `Doctorate`
    lower_edu = df[~df['education'].isin(advanced_education)]
    lower_edu_rich = lower_edu[lower_edu['salary'] == '>50K']
    # percentage with salary >50K

    lower_education_rich = round((len(lower_edu_rich) / len(lower_edu)) * 100,1)

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    min_work_hours = df['hours-per-week'].min()

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_min_hour_workers = num_min_workers[num_min_workers['salary'] == '>50K']

    rich_percentage =round( (len(rich_min_hour_workers) / len(num_min_workers)) * 100,1)

    # What country has the highest percentage of people that earn >50K?
    total_country=df['native-country'].value_counts()
    rich_country= df[df['salary'] == '>50K']['native-country'].value_counts()
    rich_percentage_country=round((rich_country/total_country)*100,1)
    highest_earning_country =rich_percentage_country.idxmax()
    highest_earning_country_percentage = rich_percentage_country.max()
    # Identify the most popular occupation for those who earn >50K in India.
    rich_indian = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = rich_indian['occupation'].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
