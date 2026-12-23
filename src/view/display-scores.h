#pragma once

struct high_score;
void display_scores(int from, int to, int note, high_score *score);

#if !defined(_WIN32) || defined(ASCIIVERSE_WINCURSES) // Asciiverse: also the Windows terminal build
void display_scores(int from, int to);
#endif
