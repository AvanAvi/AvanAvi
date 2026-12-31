"""Builds every profile image: python -m art.build --user NAME --out dist"""

import argparse
import json
import os
from pathlib import Path

from art.cards import CardRenderer
from art.github_data import GithubData
from art.scene import ControlRoomScene


class ProfileBuilder:
  """Reads the data once and writes all SVG files."""

  def __init__(self, obj_data, s_out):
    """Prepare the output folder and the project list."""
    self.obj_data = obj_data
    self.obj_out = Path(s_out)
    self.l_projects = json.loads((Path(__file__).parent / "projects.json").read_text(encoding="utf-8"))

  def build(self):
    """Write the header, the numbers panel and the project cards."""
    self.obj_out.mkdir(parents=True, exist_ok=True)
    obj_cards = CardRenderer()
    l_lamps = [d_project for d_project in self.l_projects if d_project["lamp"]][:5]
    self._write("room", ControlRoomScene(self.obj_data, l_lamps).render())
    self._write("numbers", obj_cards.numbers(self.obj_data))
    for d_project in self.l_projects:
      self._write(f"card-{d_project['id']}", obj_cards.project(d_project))

  def _write(self, s_name, s_svg):
    """Save one SVG file."""
    (self.obj_out / f"{s_name}.svg").write_text(s_svg, encoding="utf-8")

  @classmethod
  def main(cls):
    """Read the command line and build from the API or from a cached file."""
    obj_parser = argparse.ArgumentParser()
    obj_parser.add_argument("--user", default="AvanAvi")
    obj_parser.add_argument("--out", default="dist")
    obj_parser.add_argument("--data", help="cached JSON file, for a preview without the API")
    obj_args = obj_parser.parse_args()
    obj_data = (GithubData.from_file(obj_args.data) if obj_args.data
                else GithubData.from_api(obj_args.user, os.environ["GITHUB_TOKEN"]))
    cls(obj_data, obj_args.out).build()


if __name__ == "__main__":
  ProfileBuilder.main()
