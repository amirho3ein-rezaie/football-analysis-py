from data.data import data
from pandas import DataFrame
from .tools import prepare_data_prediction, select_team
from tools.func import dataframe_as_table


def favourite_accuracy(season: int, league: str, show: bool = True) -> DataFrame:
    "evaluates how often the pre-match favorite wins in head-to-head matches between two teams"

    # the basic datas
    dataframe = prepare_data_prediction(dataset=data.get_data())

    teams = [select_team(league=league), select_team(league=league)]

    # filter the data for find the matches
    condition = (
        ((dataframe["Home-Team"].isin(teams)) & (dataframe["Away-Team"].isin(teams)))
        & (dataframe["Season"] == season)
        & (dataframe["League"] == league)
    )

    dataframe = dataframe[condition]
    dataframe = dataframe[
        ["Home-Team", "Away-Team", "Home-WP", "Draw-P", "Away-WP", "Winner"]
    ]

    # add targets to the dataframe
    dataframe["Favourite"] = dataframe[["Home-WP", "Away-WP", "Draw-P"]].idxmin(axis=1)

    if show:
        print(
            "\n"
            + f"=== Favorite Prediction Accuracy: {teams[0]} vs {teams[1]} ({season} Season) ===",
            end="",
        )
        dataframe_as_table(dataframe=dataframe)

    return dataframe


def result_prediction_accuracy(
    season: int, league: str, show: bool = True
) -> DataFrame:
    "Measures how often matches of one league in one season predicted as draws home win or away win actually end in."

    dataframe = data.get_data()

    # filter the data for getting the matches
    condition = (dataframe["League"] == league) & (dataframe["Season"] == season)
    dataframe = dataframe[condition]

    # analysis data and get the main information
    temp_result = []
    prediction_columns = ["Home-WP", "Away-WP", "Draw-P"]

    for column in prediction_columns:
        filtered_data = dataframe[
            dataframe[["Home-WP", "Away-WP", "Draw-P"]].idxmin(axis=1) == column
        ]

        total = len(filtered_data)
        correct = len(filtered_data[filtered_data["Winner"] == list(column)[0]])

        temp_result.append(
            {
                "Result": column,
                "Total_Favorites": total,
                "Correct_Predictions": correct,
                "Incorrect_Predictions": total - correct,
                "Accuracy": round((correct / total * 100), 2) if total != 0 else 0,
                "Total_Matches": len(dataframe),
            }
        )

    result = DataFrame(temp_result)

    if show:
        print(
            "\n" + "=== The prediction accuracy of the all of predictions ===", end=""
        )
        dataframe_as_table(dataframe=result)

    return result
