 continue
                if not utc_str.endswith("Z"):
                    utc_str = utc_str + "Z"
                if in_window(utc_str):
                    add_match({
                        "id": f"OLDB-{code}-{item['matchID']}",
                        "league": item.get("leagueName", label),
                        "sport": "كرة القدم",
                        "home": item.get("team1", {}).get("teamName", "فريق 1"),
                        "away": item.get("team2", {}).get("teamName", "فريق 2"),
                        "utc": utc_str,
                        "channel": "غير محددة (اختر يدوياً)",
                        "source": "OpenLigaDB Live API",
                        "status": "Confirmed",
                        "trackedClub": False
                    })
            print(f"[OK] OpenLigaDB ({code}) synced.")
        except (URLError, Exception) as e:
            print(f"[WARN] OpenLigaDB ({code}) failed: {e}")

def sync_thesportsdb():
    leagues_ids = {
        "4483": "Copa del Rey",
        "4502": "Coppa Italia",
        "4399": "Egyptian Premier League"
    }
    for lid, name in leagues_ids.items():
        try:
            url = f"https://www.thesportsdb.com/api/v1/json/3/eventsnextleague.php?id={lid}"
            data = fetch_json(url)
            for ev in (data.get("events") or []):
                date_str = ev.get("dateEvent")
                time_str = ev.get("strTime") or "18:00:00"
                utc_str = f"{date_str}T{time_str}Z"
                if date_str and in_window(utc_str):
                    add_match({
                        "id": f"TSDB-{ev.get('idEvent')}",
                        "league": ev.get("strLeague", name),
                        "sport": "كرة القدم",
                        "home": ev.get("strHomeTeam", "فريق 1"),
                        "away": ev.get("strAwayTeam", "فريق 2"),
                        "utc": utc_str,
                        "channel": "غير محددة (اختر يدوياً)",
                        "source": "TheSportsDB Free API",
                        "status": "Confirmed",
                        "trackedClub": False
                    })
            print(f"[OK] TheSportsDB ({name}) synced.")
        except Exception as e:
            print(f"[WARN] TheSportsDB ({name}) failed: {e}")

def sync_euroleague():
    try:
        from euroleague_api.game_stats import GameStats
        gs = GameStats("E")
        gs.get_game_metadata_season(NOW.year)
        print("[OK] euroleague-api connected.")
    except ImportError:
        print("[INFO] euroleague-api not installed.")
    except Exception as e:
        print(f"[WARN] EuroLeague sync failed: {e}")

if __name__ == "__main__":
    sync_openligadb()
    sync_thesportsdb()
    sync_euroleague()

    all_matches.sort(key=lambda x: x["utc"])

    output = {
        "lastUpdatedUTC": NOW.isoformat(),
        "totalMatches": len(all_matches),
        "matches": all_matches
    }

    with open("matches.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=Fa
