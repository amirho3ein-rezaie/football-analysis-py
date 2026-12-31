from data.data import data
from pandas import DataFrame
from tools.func import dataframe_as_table
from .tools import select_teams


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

    result.reset_index(inplace=True)  # for not definnig the grouped by column as index

    # show the result of the analysis

    if show:
        print("\n" + "=== The frequency table of the goal distribution ===", end="")
        dataframe_as_table(dataframe=result)

    return result


def first_half_performance_team(season: int, show: bool = True) -> DataFrame:
    "Evaluates teams' performance based on their first-half results."

    # main data and dataset
    dataframe = data.get_data()
    teams = select_teams()

    # filter the dataset for getting the data of the season
    dataframe = dataframe[dataframe["Season"] == season]

    # start to analysis and getting the data and informations of the first half of teams

    temp_result = []
    for team_data in teams:

        team_name = str(team_data[0])
        team_league = str(team_data[1])

        matches = dataframe[
            (
                (dataframe["Home-Team"] == team_name)
                | (dataframe["Away-Team"] == team_name)
            )
            & (dataframe["League"] == team_league)
        ]

        total_matches = len(matches)

        wins = (
            ((matches["Home-Team"] == team_name) & (matches["HT-Winner"] == "H"))
            | ((matches["Away-Team"] == team_name) & (matches["HT-Winner"] == "A"))
        ).sum()

        draws = (matches["HT-Winner"] == "D").sum()

        losses = total_matches - (wins + draws)

        temp_result.append(
            {
                "team": team_name,
                "league": team_league,
                "season": season,
                "matches": total_matches,
                "wins": wins,
                "draws": draws,
                "losses": losses,
                "point": (wins * 3 + draws),
            }
        )

    # show and return the result of the analysis

    result = DataFrame(temp_result)

    if show:
        print(
            "\n" + "=== First Half Team Performance Comparison === ",
            end="",
        )
        dataframe_as_table(dataframe=result)

    return result


def first_half_goal_compare(season: int = 0, head: int = 0) -> DataFrame:
    "A general function for analysis the first half goal comparison."

    dataframe = data.get_data()

    # filter the data if need to
    if season != 0:
        dataframe = dataframe[dataframe["Season"] == season]

    # start to analysis and get the main data and information
    result = dataframe.groupby("League").aggregate(
        average_home_fh_goal=("Home-FHG", "mean"),
        average_away_fh_goal=("Away-FHG", "mean"),
        average_total_fh_goal=("FH-Goals", "mean"),
        total_fh_goal=("FH-Goals", "sum"),
        home_fh_goal=("Home-FHG", "sum"),
        away_fh_goal=("Away-FHG", "sum"),
        max_total_fh_goals=("FH-Goals", "max"),
        min_total_fh_goals=("FH-Goals", "min"),
        std_total_fh_goals=("FH-Goals", "std"),
    )

    result["home_goal_percentage"] = (
        result["home_fh_goal"] / result["total_fh_goal"] * 100
    )
    result["away_goal_percentage"] = (
        result["away_fh_goal"] / result["total_fh_goal"] * 100
    )

    result = result.round(2).reset_index()

    # # use head to the result if need to
    if head != 0:
        result = result.head(n=head)

    # return the result of analysis
    return result


def first_half_goal_compare_seasons(head: int, show: bool = True) -> DataFrame:
    "Anlsysis the first half goal comaprison in all seasons."

    result = first_half_goal_compare(head=head)

    if show:
        print(
            "\n" + "=== The first half goal comparison of leagues in all seasons ===",
            end="",
        )
        dataframe_as_table(dataframe=result)

    return result


def first_half_goal_compare_season(
    season: int, head: int, show: bool = True
) -> DataFrame:
    "Anlsysis the first half goal comaprison in all seasons."

    result = first_half_goal_compare(head=head, season=season)

    if show:
        print(
            "\n"
            + f"=== The first half goal comparison of leagues in {season} season ===",
            end="",
        )
        dataframe_as_table(dataframe=result)

    return result
