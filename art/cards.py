"""Project cards and the numbers panel."""

from art.pixel_font import PixelFont, SvgText


class CardRenderer:
  """Draws every image below the header."""

  S_BG = "#121924"
  S_EDGE = "#2b384b"
  S_INK = "#e6edf7"
  S_MUTED = "#9fb0c8"

  def __init__(self):
    """Create the shared font."""
    self.obj_font = PixelFont()

  def _frame(self, i_w, i_h, s_title, s_body):
    """Wrap a body in the common card frame."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {i_w} {i_h}" role="img"><title>{s_title}</title>'
            f'<rect x="1" y="1" width="{i_w - 2}" height="{i_h - 2}" rx="10" fill="{self.S_BG}" '
            f'stroke="{self.S_EDGE}" stroke-width="2"/>{s_body}</svg>')

  def project(self, d_project):
    """Return one project card."""
    d_colors = {"active": "#4ade80", "designing": "#fbbf24", "classified": "#ff6b35"}
    s_color = d_colors[d_project["status"]]
    s_body = f'<rect x="1" y="24" width="6" height="34" fill="{s_color}"/>'
    s_body += self.obj_font.path(d_project["name"], 28, 28, 3.4, self.S_INK)
    if d_project["status"] == "classified":
      l_widths = [470, 380, 430]
      s_body += "".join(f'<rect x="28" y="{76 + i * 28}" width="{i_w}" height="17" fill="#2b384b"/>'
                        for i, i_w in enumerate(l_widths))
    else:
      s_body += "".join(SvgText.line(s_line, 28, 92 + i * 27, 19, self.S_MUTED)
                        for i, s_line in enumerate(SvgText.wrap(d_project["text"], 46)[:3]))
    s_foot = f'{d_project["status"]} / {d_project["mode"]}'
    s_body += f'<rect x="28" y="178" width="12" height="12" fill="{s_color}"/>'
    s_body += self.obj_font.path(s_foot, 50, 177, 2, s_color)
    s_stack = d_project["stack"]
    s_body += self.obj_font.path(s_stack, 572 - self.obj_font.width(s_stack, 2), 177, 2, self.S_MUTED)
    return self._frame(600, 214, d_project["name"], s_body)

  def numbers(self, obj_data):
    """Return the panel with yearly figures and a bar for each week."""
    l_stats = [(obj_data.i_total, "contributions, 12 months"), (obj_data.i_active_days, "active days"),
               (obj_data.i_repos, "own public repositories"), (len(obj_data.d_languages), "languages in them")]
    s_body = ""
    for i, (i_value, s_label) in enumerate(l_stats):
      s_body += self.obj_font.path(str(i_value), 36 + i * 290, 34, 6, "#ff6b35" if i == 0 else self.S_INK)
      s_body += SvgText.line(s_label, 36 + i * 290, 106, 17, self.S_MUTED)
    i_peak = max(obj_data.l_weeks) or 1
    f_step = 1128 / len(obj_data.l_weeks)
    for i, i_count in enumerate(obj_data.l_weeks):
      # Square-root heights keep quiet weeks visible beside the busiest one.
      f_h = 4 if not i_count else 10 + 110 * (i_count / i_peak) ** .5
      s_fill = "#2b384b" if not i_count else "#ff6b35" if i_count == i_peak else "#1f6feb"
      s_body += f'<rect x="{36 + i * f_step:.1f}" y="{264 - f_h:.1f}" width="{f_step - 4:.1f}" height="{f_h:.1f}" fill="{s_fill}"/>'
    s_body += SvgText.line("52 weeks ago", 36, 292, 16, self.S_MUTED)
    s_body += SvgText.line(f"busiest week: {i_peak} contributions (square-root scale)", 600, 292, 16, self.S_MUTED, 'text-anchor="middle"')
    s_body += SvgText.line("this week", 1164, 292, 16, self.S_MUTED, 'text-anchor="end"')
    return self._frame(1200, 312, "Contributions over the last 12 months", s_body)
