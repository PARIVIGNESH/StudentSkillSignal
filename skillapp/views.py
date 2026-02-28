from django.shortcuts import render
import requests
from datetime import datetime
from .models import SkillRecord
import json


# ==========================================
# 📊 Dashboard – Public + PAT Support
# ==========================================
def dashboard(request):

    if request.method == "POST":
        username = request.POST.get("github_username")
        access_token = request.POST.get("access_token")  # Optional PAT

        if not username:
            return render(request, "dashboard.html", {
                "error": "Please enter a GitHub username!"
            })

        try:
            # ----------------------------------
            # Headers (Add PAT if provided)
            # ----------------------------------
            headers = {
                "Accept": "application/vnd.github+json",
                "User-Agent": "StudentSkillSignalApp"
            }

            if access_token:
                headers["Authorization"] = f"token {access_token}"

            # ----------------------------------
            # API URLs
            # ----------------------------------
            user_url = f"https://api.github.com/users/{username}"
            repo_url = f"https://api.github.com/users/{username}/repos?per_page=100"

            # ----------------------------------
            # API Calls
            # ----------------------------------
            user_response = requests.get(user_url, headers=headers, timeout=10)
            repo_response = requests.get(repo_url, headers=headers, timeout=10)

            # ----------------------------------
            # Error Handling
            # ----------------------------------
            if user_response.status_code == 404:
                return render(request, "dashboard.html", {
                    "error": "GitHub user not found!"
                })

            if user_response.status_code == 403:
                return render(request, "dashboard.html", {
                    "error": "Rate limit exceeded or invalid token."
                })

            if user_response.status_code != 200:
                return render(request, "dashboard.html", {
                    "error": "Failed to fetch GitHub data."
                })

            user_data = user_response.json()
            repos = repo_response.json()

            if not isinstance(repos, list):
                return render(request, "dashboard.html", {
                    "error": "Unable to fetch repositories."
                })

            # ----------------------------------
            # 📊 Stats Calculation
            # ----------------------------------
            total_stars = sum(repo.get("stargazers_count", 0) for repo in repos)
            total_forks = sum(repo.get("forks_count", 0) for repo in repos)
            repo_count = len(repos)

            # Account Age
            account_age = 0
            created_at = user_data.get("created_at")
            if created_at:
                try:
                    created_year = int(created_at[:4])
                    account_age = datetime.now().year - created_year
                except:
                    account_age = 0

            skill_index = (
                total_stars * 5 +
                total_forks * 4 +
                repo_count * 2 +
                account_age * 2
            )

            # ----------------------------------
            # 🌍 Language Percentage
            # ----------------------------------
            language_count = {}

            for repo in repos:
                lang = repo.get("language")
                if lang:
                    language_count[lang] = language_count.get(lang, 0) + 1

            total_lang_repos = sum(language_count.values())

            language_percentage = {}
            if total_lang_repos > 0:
                for lang, count in language_count.items():
                    percentage = round((count / total_lang_repos) * 100, 2)
                    language_percentage[lang] = percentage

            # ----------------------------------
            # 💾 Save to Database
            # ----------------------------------
            SkillRecord.objects.update_or_create(
                username=user_data.get("login"),
                defaults={
                    "skill_index": skill_index,
                    "stars": total_stars,
                    "forks": total_forks,
                    "repo_count": repo_count
                }
            )

            # ----------------------------------
            # Context
            # ----------------------------------
            context = {
                "username": user_data.get("login"),
                "avatar": user_data.get("avatar_url"),
                "repo_count": repo_count,
                "skill_index": skill_index,
                "stars": total_stars,
                "forks": total_forks,
                "languages": json.dumps(language_percentage)
            }

            return render(request, "dashboard.html", context)

        except Exception as e:
            print("Error:", e)
            return render(request, "dashboard.html", {
                "error": "Something went wrong while fetching data."
            })

    return render(request, "dashboard.html")


# ==========================================
# 🏆 Leaderboard
# ==========================================
def leaderboard(request):
    records = SkillRecord.objects.order_by("-skill_index")[:20]
    return render(request, "leaderboard.html", {"records": records})