import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.*;

void main() {
    solve(readInput());
}

void solve(List<String> input) {
    Map<String, List<String>> edges = new HashMap<>();

    // Build graph (directed, as in part 1)
    for (String line : input) {
        String[] parts = line.split(": ");
        String source = parts[0];
        String[] destinations = parts[1].split(" ");
        edges.put(source, Arrays.asList(destinations));
    }

    // Count paths from svr to out that go through both dac and fft
    long total = 0;

    // Option 1: svr -> ... -> dac -> ... -> fft -> ... -> out
    total += countPaths(edges, "svr", "dac") *
             countPaths(edges, "dac", "fft") *
             countPaths(edges, "fft", "out");

    // Option 2: svr -> ... -> fft -> ... -> dac -> ... -> out
    total += countPaths(edges, "svr", "fft") *
             countPaths(edges, "fft", "dac") *
             countPaths(edges, "dac", "out");

    System.out.println(total);
}

// Count all paths from start to end using DP
long countPaths(Map<String, List<String>> edges, String start, String end) {
    Map<String, Long> memo = new HashMap<>();
    return dfs(edges, start, end, memo);
}

long dfs(Map<String, List<String>> edges, String current, String target, Map<String, Long> memo) {
    if (current.equals(target)) {
        return 1;
    }

    if (memo.containsKey(current)) {
        return memo.get(current);
    }

    long count = 0;
    List<String> neighbors = edges.get(current);

    if (neighbors != null) {
        for (String next : neighbors) {
            count += dfs(edges, next, target, memo);
        }
    }

    memo.put(current, count);
    return count;
}

List<String> readInput() {
    try {
        return Files.readAllLines(Paths.get("./2025/11/input.txt"));
    } catch (IOException e) {
        e.printStackTrace();
        return List.of();
    }
}