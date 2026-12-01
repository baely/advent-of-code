void solve(List<String> input) {
    Map<String, List<String>> edges = new HashMap<>();

    for (String line : input) {
        List<String> parts = List.of(line.split(": "));
        String source = parts.getFirst();
        List<String> destinations = List.of(parts.get(1).split(" "));

        edges.put(source, destinations);
    }

    Queue<String> searches = new ArrayDeque<>();
    searches.add("you");

    int count = 0;

    while (!searches.isEmpty()) {
        String source = searches.remove();

        for (String destination : edges.get(source)) {
            if (destination.equals("out")) {
                count++;
                continue;
            }

            searches.add(destination);
        }
    }

    System.out.println(count);
}

List<String> readInput() {
    try {
        return Files.readAllLines(Paths.get("./2025/11/input.txt"));
    } catch (IOException e) {
        e.printStackTrace();
        return List.of();
    }
}

void main() {
    solve(readInput());
}