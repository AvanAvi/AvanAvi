"""The header image: a pixel-art night shift in a control room."""

from math import sin

from art.pixel_font import PixelFont


class ControlRoomScene:
  """Draws the room on a 300 x 130 grid, 4 SVG units per cell."""

  I_CELL = 4
  I_ENTRY = 38
  L_TAGLINES = ["I make machines behave predictably.",
                "I read the standard so you don't have to.",
                "Python first. Rust when it matters.",
                "Currently building something in stealth."]
  S_CSS = """
.tw{animation:tw 4s steps(2) infinite}@keyframes tw{50%{opacity:.25}}
.led{animation:tw 1.7s steps(2) infinite}
.log{animation:log 40s linear infinite}
.tag{opacity:0;animation:tag 16s infinite}@keyframes tag{0%,1%{opacity:0}3%,23%{opacity:1}25%,100%{opacity:0}}
.wave{animation:wave 3s linear infinite}@keyframes wave{to{transform:translateX(-96px)}}
.rock{animation:rock 26s linear infinite}
@keyframes rock{0%,4%{transform:translate(0,0)}66%,70%{transform:translate(272px,-136px)}78%,100%{transform:translate(0,0)}}
.man{animation:man 26s linear infinite}
@keyframes man{0%,4%{transform:translate(0,0)}66%,74%{transform:translate(272px,-136px)}97%,100%{transform:translate(0,0)}}
.bot{animation:bot 38s linear infinite}@keyframes bot{0%,100%{transform:translateX(0)}50%{transform:translateX(420px)}}
.type{animation:type .5s steps(2) infinite}@keyframes type{50%{transform:translateY(4px)}}
.steam{animation:steam 3s steps(4) infinite}@keyframes steam{to{transform:translateY(-16px);opacity:0}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.t0{opacity:1}}
"""

  def __init__(self, obj_data, l_projects):
    """Keep the live data and the project list."""
    self.obj_data = obj_data
    self.l_projects = l_projects
    self.obj_font = PixelFont()

  def render(self):
    """Return the full SVG document."""
    s_log_css = f"@keyframes log{{to{{transform:translateY(-{len(self.obj_data.l_commits) * self.I_ENTRY}px)}}}}"
    l_parts = [self._wall(), self._window(), self._telescope(), self._board(), self._lamps(),
               self._rack(), self._desk(), self._operator(), self._floor_robot()]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" role="img">'
            '<title>Avan Avi: a pixel-art control room at dusk, with recent commits on the screen</title>'
            f'<style>{self.S_CSS}{s_log_css}</style><clipPath id="all"><rect width="1200" height="520" rx="14"/>'
            f'</clipPath><g clip-path="url(#all)" shape-rendering="crispEdges">{"".join(l_parts)}</g></svg>')

  def _r(self, f_x, f_y, f_w, f_h, s_fill, s_extra=""):
    """Return one rectangle given in cells."""
    i_c = self.I_CELL
    return (f'<rect x="{f_x * i_c:g}" y="{f_y * i_c:g}" width="{f_w * i_c:g}" '
            f'height="{f_h * i_c:g}" fill="{s_fill}" {s_extra}/>')

  def _wall(self):
    """Draw wall panels and the floor."""
    s_out = self._r(0, 0, 300, 108, "#1b2430") + self._r(0, 108, 300, 22, "#11161f")
    s_out += "".join(self._r(i_x, 0, 1, 108, "#18202b") for i_x in range(24, 300, 25))
    s_out += self._r(0, 104, 300, 4, "#263243") + self._r(0, 108, 300, 1, "#0b0f16")
    s_out += "".join(self._r(i_x, 112 + 6 * (i_x // 20 % 3), 14, 1, "#171e29") for i_x in range(4, 300, 20))
    return s_out + "".join(self._r(24 + 6 * i, 110 + 4 * i, 92, 4, "#ff6b35", 'opacity=".07"') for i in range(4))

  def _window(self):
    """Draw the dusk view, with Sisyphus at work on the ridge."""
    l_sky = ["#141a3c", "#1d2050", "#2f2763", "#4b2d6f", "#753672", "#a8446a", "#d95d56", "#ff8a4a", "#ffb35c"]
    s_out = self._r(8, 8, 128, 74, "#3a4a60")
    s_out += '<clipPath id="win"><rect x="40" y="40" width="496" height="280"/></clipPath><g clip-path="url(#win)">'
    s_out += "".join(self._r(10, 10 + 8 * i, 124, 8, s_c) for i, s_c in enumerate(l_sky))
    l_stars = [(18, 14), (33, 22), (47, 13), (58, 27), (71, 17), (84, 12), (25, 33), (118, 15), (129, 24), (99, 20)]
    s_out += "".join(self._r(i_x, i_y, 1, 1, "#fff1d6", f'class="tw" style="animation-delay:-{i * .7:.1f}s"')
                     for i, (i_x, i_y) in enumerate(l_stars))
    s_out += self._disc(36, 46, 6, "#ffe2a8")
    s_out += "".join(self._r(i_x, round(60 - 5 * sin(i_x / 9) - 3 * sin(i_x / 4)), 2, 30, "#5b2f62") for i_x in range(10, 134, 2))
    # The ridge climbs one cell for every two, the same slope the keyframes use.
    s_out += "".join(self._r(i_x, self._ridge(i_x), 2, 60, "#1a1530") for i_x in range(10, 134, 2))
    s_man = (self._r(44, 65, 2, 2, "#ffd9b0") + self._r(43, 67, 3, 4, "#ff6b35") + self._r(46, 67, 3, 1, "#ffd9b0")
             + self._r(42, 71, 1, 3, "#ffd9b0") + self._r(45, 71, 1, 2, "#ffd9b0"))
    s_rock = self._disc(52, 66, 4, "#8b93a7") + self._r(50, 64, 2, 1, "#b8bfce") + self._r(53, 67, 2, 1, "#687087")
    s_out += f'<g class="man">{s_man}</g><g class="rock">{s_rock}</g></g>'
    s_out += self._r(50, 10, 1, 70, "#3a4a60") + self._r(92, 10, 1, 70, "#3a4a60")
    return s_out + self._r(5, 81, 134, 3, "#50637e") + self._r(5, 84, 134, 1, "#141b25")

  @staticmethod
  def _ridge(i_x):
    """Return the ridge height at one column."""
    if i_x < 40:
      return 75
    return 75 - (i_x - 40) // 2 if i_x <= 126 else 32 + (i_x - 126) * 3

  def _disc(self, i_cx, i_cy, i_radius, s_fill):
    """Return a pixel disc as horizontal rows."""
    s_out = ""
    for i_dy in range(-i_radius, i_radius + 1):
      i_half = int((i_radius ** 2 + i_radius * .6 - i_dy ** 2) ** .5) if i_radius ** 2 + i_radius * .6 >= i_dy ** 2 else 0
      s_out += self._r(i_cx - i_half, i_cy + i_dy, 2 * i_half + 1, 1, s_fill)
    return s_out

  def _telescope(self):
    """Draw the telescope that points at the moon side of the sky."""
    s_out = "".join(self._r(12 + i, 86 - i, 5, 5, "#c9d4e5" if i < 14 else "#1f6feb") for i in range(20))
    s_out += self._r(10, 90, 4, 4, "#50637e") + self._r(21, 84, 5, 5, "#ff6b35")
    s_out += "".join(self._r(22 - i // 2, 89 + i, 2, 1, "#7c8da6") + self._r(23 + i // 2, 89 + i, 2, 1, "#7c8da6")
                     for i in range(24))
    return s_out + self._r(23, 89, 1, 22, "#50637e")

  def _board(self):
    """Draw the LED name board with rotating taglines."""
    s_out = self._r(146, 7, 148, 36, "#0b0f16") + self._r(147, 8, 146, 34, "#121924")
    s_out += self.obj_font.path("AVAN AVI", 608, 46, 11, "#ff6b35")
    for i, s_line in enumerate(self.L_TAGLINES):
      f_x = 608
      s_out += self.obj_font.path(s_line, f_x, 140, 2, "#9ecbff",
                                  f'class="tag t{i}" style="animation-delay:{i * 4}s"')
    return s_out

  def _lamps(self):
    """Draw one status lamp per project."""
    s_out = ""
    for i, d_project in enumerate(self.l_projects):
      f_x = 146 + i * 30
      b_active = d_project["status"] == "active"
      s_out += self._r(f_x, 46, 28, 8, "#0b0f16")
      s_out += self._r(f_x + .5, 46.5, 27, 7, "#12402a" if b_active else "#4a3510")
      s_out += self._r(f_x + 1.5, 48.5, 2, 3, "#4ade80" if b_active else "#fbbf24",
                       f'class="led" style="animation-delay:-{i * .4:.1f}s"')
      s_out += self.obj_font.path(d_project["lamp"], (f_x + 4.5) * 4, 194, 1.5, "#c8f7d8" if b_active else "#ffe3a3")
    return s_out

  def _rack(self):
    """Draw the rack: one unit per language, one light per repository."""
    s_out = self._r(262, 58, 32, 54, "#0b0f16") + self._r(263, 59, 30, 52, "#263243")
    for i, (s_name, i_count) in enumerate(list(self.obj_data.d_languages.items())[:8]):
      f_y = 60 + i * 6.25
      s_out += self._r(264, f_y, 28, 5.5, "#121924")
      s_out += self.obj_font.path(s_name[:11].upper(), 1061, f_y * 4 + 2, 1.5, "#d7e3f4")
      s_out += "".join(self._r(265.25 + i_led * 2, f_y + 3.75, 1.25, 1, "#58a6ff" if i_led % 3 else "#ff6b35",
                               f'class="led" style="animation-delay:-{(i * 5 + i_led * 3) % 17 / 10}s"')
                       for i_led in range(min(i_count, 13)))
    return s_out

  def _desk(self):
    """Draw the desk, the commit screen, the trace screen and the coffee."""
    s_out = self._r(140, 93, 118, 4, "#50637e") + self._r(140, 97, 118, 1, "#141b25")
    s_out += "".join(self._r(i_x, 98, 3, 14, "#3a4a60") for i_x in (143, 252))
    s_out += self._r(208, 88, 8, 5, "#3a4a60") + self._r(174, 57, 76, 32, "#0b0f16") + self._r(175, 58, 74, 30, "#0d1b2e")
    s_out += '<clipPath id="crt"><rect x="708" y="238" width="280" height="110"/></clipPath><g clip-path="url(#crt)"><g class="log">'
    l_lines = self.obj_data.l_commits * 2
    for i, (s_repo, s_title) in enumerate(l_lines[:len(self.obj_data.l_commits) + 4]):
      s_title = s_title if len(s_title) <= 31 else s_title[:29] + ".."
      s_out += self.obj_font.path(s_repo[:31], 708, 242 + i * self.I_ENTRY, 1.5, "#ff9b6e")
      s_out += self.obj_font.path(s_title, 708, 257 + i * self.I_ENTRY, 1.5, "#9ecbff")
    s_out += "</g></g>"
    s_out += self._r(142, 60, 28, 20, "#0b0f16") + self._r(143, 61, 26, 18, "#0d1b2e") + self._r(154, 80, 4, 13, "#3a4a60")
    s_out += '<clipPath id="osc"><rect x="572" y="244" width="104" height="72"/></clipPath><g clip-path="url(#osc)"><g class="wave">'
    l_wave = [6, 5, 3, 2, 1, 2, 3, 5, 6, 7, 9, 10, 11, 10, 9, 7]
    s_out += "".join(self._r(143 + i * 1.5, 62.5 + l_wave[i % 16], 1.5, 1.5, "#ffb35c") for i in range(40)) + "</g></g>"
    s_out += self._r(240, 90, 5, 3, "#ff6b35") + self._r(245, 90.5, 1.5, 1.5, "#c94f22")
    return s_out + "".join(self._r(241 + i * 2, 88 - i, 1, 1, "#d7e3f4",
                                   f'class="steam" style="animation-delay:-{i * 1.4}s"') for i in range(2))

  def _operator(self):
    """Draw the hooded operator from behind, in a chair."""
    s_out = self._r(152, 80, 9, 9, "#0a0d14") + self._r(151, 82, 11, 6, "#0a0d14") + self._r(151, 83, 11, 2, "#ff6b35")
    s_out += f'<g class="type">{self._r(162, 84, 4, 1, "#ff6b35")}{self._r(163, 86, 3, 1, "#ff6b35")}</g>'
    s_out += self._r(147, 89, 19, 12, "#0f1420") + f'<g class="type">{self._r(145, 91, 3, 5, "#0f1420")}</g>' + self._r(165, 91, 3, 5, "#0f1420")
    s_out += self._r(148, 94, 17, 13, "#1f6feb") + self._r(149, 95, 15, 1, "#58a6ff") + self._r(155, 107, 3, 6, "#50637e")
    return s_out + self._r(149, 113, 15, 2, "#50637e") + self._r(148, 115, 3, 2, "#0b0f16") + self._r(162, 115, 3, 2, "#0b0f16")

  def _floor_robot(self):
    """Draw the small cleaning robot."""
    s_out = self._r(32, 121, 12, 3, "#c9d4e5") + self._r(33, 120, 10, 1, "#e8eef7") + self._r(37, 118, 2, 2, "#ff6b35", 'class="led"')
    return f'<g class="bot">{s_out}{self._r(33, 124, 2, 1, "#0b0f16")}{self._r(41, 124, 2, 1, "#0b0f16")}</g>'
