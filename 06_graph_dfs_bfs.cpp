#include <iostream>
#include <vector>
#include <queue>
#include <string>
using namespace std;

const int N = 6;
string place[N] = {"College", "Bus Stop", "Canteen", "Library", "Hostel", "Hospital"};

int matrix[N][N] = {0};
vector<int> adjList[N];

void addRoad(int a, int b) {
    matrix[a][b] = 1;
    matrix[b][a] = 1;
    adjList[a].push_back(b);
    adjList[b].push_back(a);
}

void showMatrix() {
    cout << "\nAdjacency Matrix:\n";
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            cout << matrix[i][j] << " ";
        }
        cout << "  <- " << i << " " << place[i] << "\n";
    }
}

void showList() {
    cout << "\nAdjacency List:\n";
    for (int i = 0; i < N; i++) {
        cout << place[i] << " : ";
        for (int next : adjList[i]) {
            cout << "[" << place[next] << "] ";
        }
        cout << "\n";
    }
}

void dfsMatrix(int current, bool visited[]) {
    visited[current] = true;
    cout << "[" << place[current] << "] ";
    for (int j = 0; j < N; j++) {
        if (matrix[current][j] == 1 && !visited[j]) {
            dfsMatrix(j, visited);
        }
    }
}

void dfsList(int current, bool visited[]) {
    visited[current] = true;
    cout << "[" << place[current] << "] ";
    for (int next : adjList[current]) {
        if (!visited[next]) {
            dfsList(next, visited);
        }
    }
}

void bfsMatrix(int start) {
    bool visited[N] = {false};
    queue<int> q;
    visited[start] = true;
    q.push(start);
    while (!q.empty()) {
        int current = q.front();
        q.pop();
        cout << "[" << place[current] << "] ";
        for (int j = 0; j < N; j++) {
            if (matrix[current][j] == 1 && !visited[j]) {
                visited[j] = true;
                q.push(j);
            }
        }
    }
}

void bfsList(int start) {
    bool visited[N] = {false};
    queue<int> q;
    visited[start] = true;
    q.push(start);
    while (!q.empty()) {
        int current = q.front();
        q.pop();
        cout << "[" << place[current] << "] ";
        for (int next : adjList[current]) {
            if (!visited[next]) {
                visited[next] = true;
                q.push(next);
            }
        }
    }
}

int main() {
    addRoad(0, 1);
    addRoad(0, 2);
    addRoad(0, 3);
    addRoad(1, 5);
    addRoad(2, 4);
    addRoad(3, 4);

    showMatrix();
    showList();

    bool visited1[N] = {false};
    cout << "\nDFS using Matrix: ";
    dfsMatrix(0, visited1);

    bool visited2[N] = {false};
    cout << "\nDFS using List:   ";
    dfsList(0, visited2);

    cout << "\nBFS using Matrix: ";
    bfsMatrix(0);

    cout << "\nBFS using List:   ";
    bfsList(0);

    cout << "\n";
    return 0;
}
