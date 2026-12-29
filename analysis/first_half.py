from data.data import data
from pandas import DataFrame
from tools.func import dataframe_as_table


def first_half_results(season: int, league: str, show: bool = True) -> DataFrame:
    "Analysis the number of home wins, draws, and away wins in the first half."

    dataframe = data.get_data()

    # filter the dataframe and get the matches of the league and season
    condition = (dataframe["League"] == league) & (dataframe["Season"] == season)
    dataframe = dataframe[condition]

    # get the main data and information
    result = dataframe.groupby("HT-Winner").aggregate(matches=("HT-Winner", "count"))
    result["relative_frequency"] = round(result["matches"] / len(dataframe) * 100, 2)
    result["cumulative_frequency"] = result["matches"].cumsum().round(2)
    result["cumulative_relative_frequency"] = (
        result["relative_frequency"].cumsum().round(2)
    )

    result.reset_index(inplace=True)  # for not define the HT-Winner as index

    # # rename the columns
    result["HT-Winner"] = result["HT-Winner"].str.replace("H", "Home-Win")
    result["HT-Winner"] = result["HT-Winner"].str.replace("A", "Away-Win")
    result["HT-Winner"] = result["HT-Winner"].str.replace("D", "Draw")

    # show the result
    if show:
        print("\n" + "=== The frequency table of the first half results ===", end="")
        dataframe_as_table(dataframe=result)

    return result


def first_half_goal_frequency(season: int, league: str, show: bool = True) -> DataFrame:
    "Analyzes the frequency distribution of goals scored in the first half."

    dataframe = data.get_data()

    # filter the data to get the matches in the league and season
    dataframe = dataframe[
        (dataframe["League"] == league) & (dataframe["Season"] == season)
    ]

    # start the anlysis the dataframe to make the frequency table of goals

    # # group by the dataframe and add the main frequency column
    result = dataframe.groupby("FH-Goals").aggregate(frequency=("FH-Goals", "count"))

    # # add some other columns to the frequency table
    result["cumulative_frequency"] = result["frequency"].cumsum().astype("Int16")
    result["relative_frequency"] = (
        result["frequency"] / result["frequency"].sum() * 100
    ).round(2)
    result["cumulative_relative_frequency"] = result["relative_frequency"].cumsum()

    result.reset_index(inplace=True)  # rest the index for not definnig the grouped by column as index

    # show the result of the analysis

    if show:
        print("\n" + "=== The frequency table of the goal distribution ===", end="")
        dataframe_as_table(dataframe=result)

    return result
