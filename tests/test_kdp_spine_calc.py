import json
import math

import pytest

from kdp_spine_calc import BLEED_INCHES, PAPERS, calculate_cover, main


@pytest.mark.parametrize(
    ("paper", "coefficient"),
    [
        ("bw-white", 0.002252),
        ("bw-cream", 0.0025),
        ("color-standard", 0.002347),
        ("color-premium", 0.002252),
    ],
)
def test_spine_width_uses_paper_formula(paper, coefficient):
    result = calculate_cover(200, paper)

    assert result.spine_width_inches == pytest.approx(200 * coefficient)


def test_cover_size_includes_outer_bleed_and_spine():
    result = calculate_cover(100, "bw-white", trim_width_inches=5.5, trim_height_inches=8.5)

    assert result.cover_width_inches == pytest.approx(
        2 * 5.5 + 100 * PAPERS["bw-white"].spine_inches_per_page + 2 * BLEED_INCHES
    )
    assert result.cover_height_inches == pytest.approx(8.5 + 2 * BLEED_INCHES)
    assert result.bleed_each_outer_edge_inches == BLEED_INCHES


def test_pixel_dimensions_round_up_to_whole_pixels():
    result = calculate_cover(25, "bw-cream", trim_width_inches=5, trim_height_inches=8, dpi=300)

    assert result.cover_width_pixels == math.ceil(result.cover_width_inches * 300)
    assert result.cover_height_pixels == math.ceil(result.cover_height_inches * 300)


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"page_count": 23, "paper_type": "bw-white"}, "at least 24"),
        ({"page_count": 24, "paper_type": "unknown"}, "unsupported paper type"),
        ({"page_count": 24, "paper_type": "bw-white", "trim_width_inches": 0}, "greater than zero"),
        ({"page_count": 24, "paper_type": "bw-white", "trim_height_inches": float("inf")}, "greater than zero"),
        ({"page_count": 24, "paper_type": "bw-white", "dpi": 0}, "DPI"),
    ],
)
def test_invalid_inputs_are_rejected(kwargs, message):
    with pytest.raises(ValueError, match=message):
        calculate_cover(**kwargs)


def test_cli_prints_json(capsys):
    assert main(["100", "--paper", "bw-cream", "--json"]) == 0

    output = json.loads(capsys.readouterr().out)
    assert output["page_count"] == 100
    assert output["paper_type"] == "bw-cream"
    assert output["cover_height_pixels"] == 2775
