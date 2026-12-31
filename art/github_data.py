"""Reads the public GitHub data the images need."""

import json
import urllib.request
from collections import Counter


class GithubData:
  """Holds languages, recent commits and contribution days for one user."""

  S_API = "https://api.github.com"
  S_QUERY = ("query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{"
             "weeks{contributionDays{date contributionCount}}}}}}")

  def __init__(self, d_data):
    """Store the plain dictionary form, the same shape as the cached JSON."""
    self.i_repos = d_data["repos"]
    self.d_languages = d_data["languages"]
    self.l_commits = d_data["commits"]
    self.l_weeks = d_data["weeks"]
    self.i_active_days = d_data["active_days"]

  @property
  def i_total(self):
    """Return the contributions in the last year."""
    return sum(self.l_weeks)

  @classmethod
  def from_file(cls, s_path):
    """Load cached data, used for the local preview."""
    with open(s_path, encoding="utf-8") as obj_file:
      return cls(json.load(obj_file))

  @classmethod
  def from_api(cls, s_user, s_token):
    """Fetch live data. Any API error stops the build, so old images stay online."""
    l_repos, i_page = [], 1
    while l_page := cls._call(f"/users/{s_user}/repos?per_page=100&sort=pushed&page={i_page}", s_token):
      l_repos += l_page
      i_page += 1
    l_own = [d_repo for d_repo in l_repos if not d_repo["fork"] and d_repo["name"] != s_user]
    d_reply = cls._call("/graphql", s_token, {"query": cls.S_QUERY, "variables": {"login": s_user}})
    if d_reply.get("errors"):
      raise RuntimeError(d_reply["errors"])
    d_calendar = d_reply["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    l_weeks = [[d_day["contributionCount"] for d_day in d_week["contributionDays"]]
               for d_week in d_calendar["weeks"]]
    return cls({
      "repos": len(l_own),
      "languages": dict(Counter(d_repo["language"] for d_repo in l_own if d_repo["language"]).most_common()),
      "commits": cls._commits(s_user, [d_repo for d_repo in l_own if d_repo["size"]][:5], s_token),
      "weeks": [sum(l_days) for l_days in l_weeks],
      "active_days": sum(i_count > 0 for l_days in l_weeks for i_count in l_days),
    })

  @classmethod
  def _commits(cls, s_user, l_repos, s_token):
    """Return the newest commit titles across the given repositories."""
    l_found = []
    for d_repo in l_repos:
      for d_item in cls._call(f"/repos/{s_user}/{d_repo['name']}/commits?per_page=8", s_token):
        d_commit = d_item["commit"]
        s_title = d_commit["message"].splitlines()[0] if d_commit["message"] else ""
        if "[bot]" not in d_commit["author"]["name"] and not s_title.startswith("Merge "):
          l_found.append((d_commit["author"]["date"], d_repo["name"], s_title))
    return [[s_repo, s_title] for _, s_repo, s_title in sorted(l_found, reverse=True)[:12]]

  @classmethod
  def _call(cls, s_path, s_token, d_body=None):
    """Send one API request and return the decoded JSON."""
    obj_request = urllib.request.Request(
      cls.S_API + s_path,
      data=json.dumps(d_body).encode() if d_body else None,
      headers={"Authorization": f"Bearer {s_token}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(obj_request, timeout=30) as obj_reply:
      return json.load(obj_reply)
