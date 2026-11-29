class Solution {
  List<bool> friendRequests(
      int n, List<List<int>> restrictions, List<List<int>> requests) {
    final List<int> parent = List<int>.generate(n, (i) => i);

    int find(int x) {
      while (parent[x] != x) {
        parent[x] = parent[parent[x]];
        x = parent[x];
      }
      return x;
    }

    final List<bool> result = <bool>[];

    for (final req in requests) {
      final int rootU = find(req[0]);
      final int rootV = find(req[1]);

      if (rootU == rootV) {
        result.add(true);
        continue;
      }

      bool canBeFriends = true;
      for (final res in restrictions) {
        final int rootX = find(res[0]);
        final int rootY = find(res[1]);

        if ((rootX == rootU && rootY == rootV) ||
            (rootX == rootV && rootY == rootU)) {
          canBeFriends = false;
          break;
        }
      }

      if (canBeFriends) {
        parent[rootU] = rootV;
      }
      result.add(canBeFriends);
    }

    return result;
  }
}
