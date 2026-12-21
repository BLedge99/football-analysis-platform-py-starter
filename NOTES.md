# Candidate Notes

## What I changed
I added 3 files:
app/lib/stats.py - contains the maths for the stats calculations, defines four methods and two dataclasses for holding data. 
app/templates/team_stats.html - jinja template for the team_stats route, added to declutter the stats table. 
tests/test_stats.py - test file with some tests to check if the stats functions are working correctly 

I also changed 5 files:
app/services/football.py - changed the get_stats_data method so that it directly returns a list of StatsRow objects rather than raw matches. 

app/store/football_store.py - added a new method read_standings_for_season that takes the latest snapshot for a specified season, also added a helper method to cut down on redundant shared code between read_latest_standings and read_standings_for_season (method joins StandingsSnapshots with Team to associate data such as Team name and crest.)

app/templates/stats.html - Changed empty placeholder to a table mirroring the style of standings.html that shows a league table with some of the stats generated in stats.py

app/web/pages.py - Added the new route for team_stats which takes team_id and uses competition and season to find the correct StatsRow object for the team and renders the stats.

tests/test_pages.py - Changed the stats page tests to assert the placeholder is not there anymore. 

## Tradeoffs
The team_stats route is a seperate route from /stats and thus doesn't follow the exact wording of the task, however I felt this was a better tradeoff than having all the stats crammed into a single table as this looked very cluttered and out of place in the context of the clean and professional standings table. 

Use of setdefault isn't particuarly efficient in calculate_by_home_away, as it calls 

## What I would improve with more time
Change the stats page to just use matches rather than a mix of standings and matches. I initially used only standings (see commit 60b23ae1b5f50c3879a49a2d0812268e7669f7be) however I wanted to add home/away based stats so had to use matches. Using both allows for discrepencies, for example avg goals for is computed based off of standings rows whereas home avg goals is computed by iterating over all the match rows. 

It would really nice to get some more advanced stats such as xG, possession and goal scorers/assisters, this would be possible as you could use the utc_date, score and involved teams to disambiguate games, then look them up against an external API to get the additional data. 

It would also be nice to have a match route, where the user can click on a specific game to see some context around it, rather than just printing a string. For example the match page could show context around the game such as the two invovlved teams form leading up to the game (ie their last 5 match results) and if applicable could also show their upcoming fixtures/results of their subsequent games. It could also show a head to head record of previous meetings between the two teams with scorelines, home/away stats and other stats ie GD. 

I would write tests for the API route rather than just for the maths of stats, as currently I just set them to test that it's not the placeholder file so nothing is really being tested. Add tests to ensure the stats are rendered with valid teams/competitions and edge cases like an unknown team are handled. 

## Tools used
List any documentation, search, editor tools, or AI assistance used.

I used VS Code as a code editor which includes Copilot AI Powered inline suggestions.
I also used opencode with Hy4 flash free to aide coding, asking it for guidance and code assistance, especially with the team_stats.html and stats.html templates. 
I also used the following links for help and guidance:
https://jinja.palletsprojects.com/en/stable/templates/
https://docs.python.org/3/library/dataclasses.html

