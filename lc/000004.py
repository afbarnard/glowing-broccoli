# 4. Median of Two Sorted Arrays
#
# Given two sorted arrays `nums1` and `nums2` of size m and n
# respectively, return the median of the two sorted arrays.
#
# The overall run time complexity should be O(log(m + n)).
#
#
# Example 1:
#   Input: nums1 = [1,3], nums2 = [2]
#   Output: 2.00000
#   Explanation: merged array = [1,2,3] and median is 2.
#
# Example 2:
#   Input: nums1 = [1,2], nums2 = [3,4]
#   Output: 2.50000
#   Explanation: merged array = [1,2,3,4] and median is (2 + 3) / 2 = 2.5.
#
#
# Constraints:
# * nums1.length == m
# * nums2.length == n
# * 0 <= m <= 1000
# * 0 <= n <= 1000
# * 1 <= m + n <= 2000
# * -106 <= nums1[i], nums2[i] <= 106


# Idea 1: Merge 2 arrays until median is found.  O(m + n).
#
# Idea 2: Quick select across both arrays.  How?  I actually mean binary
# search because they're already sorted.


# Properties
#
# Let n_nums = len(nums1) + len(nums2).  Median m is found when first k1
# numbers from nums1 are <= m and first k2 numbers from nums2 <= m and
# k1 + k2 == floor(n_nums / 2).  Let m_lo = max(nums1[k1 - 1], nums2[k2
# - 1]).  Then m == m_lo if n_nums is odd.  Else, let m_hi =
# min(nums1[k1], nums2[k2]).  Then m == (m_lo + m_hi) / 2.
#
#
# Explore cases in pseudo-Prolog
#
# % API
# median([], [], Median) :- error("Empty input").
# median(Nums1, Nums2, Median) :-
#   Len is length(Nums1) + length(Nums2),
#   Index is floor((Len - 1) / 2), % 1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 2, etc.
#   % Whether median needs 1 or 2 numbers
#   Parity is 2 - mod(Len, 2), % ∈ {1, 2}
#   % Call helpers
#   _median__merge_phase(Nums1, Nums2, Index, Parity, Median).
#
# % Merge phase (proceeds as if merging lists -> discard elements until
# % median is next 1 or 2 numbers)
# _median__merge_phase(Ns1, Ns2, I=0, P, M) :-
#   _median__calc(Ns1, Ns2, P, M).
# _median__merge_phase(Ns1, Ns2, I, P, M) :-
#   I > 0,
#   (Ns1 = [], Ns2 = [N | T], _median__merge_phase([], T, I - 1, P, M);
#    Ns1 = [N | T], Ns2 = [], _median__merge_phase([], T, I - 1, P, M);
#    Ns1 = [N1 | T1], Ns2 = [N2 | T2],
#    (N1 <= N2,
#     _median__merge_phase(T1, Ns2, I - 1, P, M);
#     _median__merge_phase(Ns1, T2, I - 1, P, M))).
# % Debug
# _median__merge_phase(Ns1, Ns2, I, P, M) :- error(Ns1, Ns2, I, P).
#
# % Calculate the median
# _median__calc([], [], P, M) :- error("Empty input").
# _median__calc([], [N | _], P=1, M) :- M = N.
# _median__calc([], [N1, N2 | _], P=2, M) :- M is (N1 + N2) / 2.
# _median__calc(Ns, [], P, M) :- _median__calc([], Ns, P, M).
# _median__calc(Ns1 = [N1 | _], Ns2 = [N2 | _], P, M) :-
#   N1 > N2,
#   _median__calc(Ns2, Ns1, P, M).
# _median__calc([N1 | _], [N2 | _], P=1, M) :- N1 <= N2, M = N1.
# _median__calc([N1 | T1], [N2 | T2], P=2, M) :-
#   N1 <= N2,
#   (T1 = []; T1 = [N3 | _], N2 <= N3),
#   M is (N1 + N2) / 2.
# _median__calc([N1, N3 | _], [N2 | _], P=2, M) :-
#   N1 <= N3 <= N2,
#   M is (N1 + N3) / 2.
# % Debug
# _median__calc(Ns1, Ns2, P, M) :- error(Ns1, Ns2, P).


# Examples
#
# nums1 = [24, 31, 34, 88, 90]
# nums2 = [7, 9, 14, 38, 42, 60, 69, 75, 86, 87]
#
# Merged:
#  1  2   3      4   5   6      7   8   9  10  11  12  13     14  15
# [7, 9, 14] + [24, 31, 34] + [38, 42, 60, 69, 75, 86, 87] + [88, 90]
# Median: 42

def sorted_2arrays_smallest_at(nums1, nums2, k):
    pass
