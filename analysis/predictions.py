from data.data import data
from pandas import DataFrame
from .tools import prepare_data_prediction
from .tools import select_team


def favourite_accuracy(season: int, league: str, show: bool = True) -> DataFrame:
    "evaluates how often the pre-match favorite wins in head-to-head matches between two teams"

    # the basic datas
    dataframe = prepare_data_prediction(dataset=data.get_data())

    teams = [select_team(league=league), select_team(league=league)]

    # filter the data for find the matches
    condition = (
        (dataframe["Home-Team"] in teams) | (dataframe["Away-Team"] in teams)
    ) & (dataframe["Season"] == season)

    dataframe = dataframe[condition]

    print(dataframe)
