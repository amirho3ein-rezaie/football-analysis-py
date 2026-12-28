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
