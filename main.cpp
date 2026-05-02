#include <iostream>
#include <winsock2.h>
#include <string>
#include <sstream>
#include <vector>

class Node {
public:
    int player;
    Node* next;

    Node(int p) : player(p), next(nullptr) {}
};

class Game {
private:
    Node* head;
    int totalPlayers;

public:
    Game(int n) {
        totalPlayers = n;
        head = createPlayers(n);
    }

    Node* createPlayers(int n) {
        if (n < 1) return nullptr;

        Node* head = new Node(1);
        Node* last = head;

        for (int i = 2; i <= n; i++) {
            Node* newNode = new Node(i);
            last->next = newNode;
            last = newNode;
        }

        last->next = head; // Make the list circular
        return head;
    }

std::string JosephsProblem(int k, int start, bool clockwise)
{
  Node* current = head;
 for (int i =1; i < start; i++)
 current = current->next;
 std::string result;
 int n = totalPlayers;

 while (n >1) {
 result += "Remaining Players: ";
 for (Node* temp = current; n >0; n--, temp = temp->next)
 result += std::to_string(temp->player) + " ";
 result += "\n";

 for (int i =1; i < k; i++)
 current = current->next;

 result += "Player " + std::to_string(current->player) + " is killed.\n";
 Node* toDelete = current;
 current = (clockwise ? current->next : current->next);
 for (Node* prev = head; prev->next != toDelete; prev = prev->next)
 prev->next = current;
 delete toDelete;
 n--; }



 result += "Player " + std::to_string(current->player) + " is the last survivor!\n";
 return result;
}

    ~Game() {
        // Clean up the linked list
        if (head) {
            Node* current = head;
            Node* nextNode;
            do {
                nextNode = current->next;
                delete current;
                current = nextNode;
            } while (current != head);
        }
    }
};

void processClient(SOCKET clientSocket) {
    char buffer[1024];
    int recv_len;

    // Data Receiving
    recv_len = recv(clientSocket, buffer, sizeof(buffer) - 1, 0);
    if (recv_len > 0) {
        buffer[recv_len] = '\0'; // Null-terminate the received string
        std::string config(buffer);// Parse the configuration
        std::stringstream ss(config);
        std::string token;
        std::vector<int> params;
        char direction;
        while (std::getline(ss, token, ',')) {
            params.push_back(std::stoi(token));
        }
        direction = config.back(); // Get the direction (C or A)
        params.pop_back(); // Remove the direction from the params

        int n = params[0]; // Number of people
        int start = params[1]; // Starting position
        int k = params[2]; // Number to skip
        bool clockwise = (direction == 'C');

        //Data Transferring
        Game game(n);
        std::string result = game.JosephsProblem(k, start, clockwise);
        send(clientSocket, result.c_str(), result.size(), 0);// Send the result back to the client
    }

    closesocket(clientSocket);
}

int main() {
    WSADATA wsaData;
    SOCKET serverSocket, clientSocket;
    struct sockaddr_in server, client;
    int c;

    // Initialize Winsock
    if (WSAStartup(MAKEWORD(2, 2), &wsaData) != 0) {
        std::cout << "Failed to initialize Winsock. Error Code : " << WSAGetLastError() << std::endl;
        return 1;
    }

    // Create socket
    serverSocket = socket(AF_INET, SOCK_STREAM, 0);
    if (serverSocket == INVALID_SOCKET) {
        std::cout << "Could not create socket: " << WSAGetLastError() << std::endl;
        return 1;
    }

    // Giving Sock It's Required Values
    server.sin_family = AF_INET;
    server.sin_addr.s_addr = INADDR_ANY;
    server.sin_port = htons(8080);

    // Bind
    if (bind(serverSocket, (struct sockaddr *)&server, sizeof(server)) == SOCKET_ERROR) {
        std::cout << "Bind failed with error code : " << WSAGetLastError() << std::endl;
        return 1;
    }

    // Listen
    listen(serverSocket, 3);
    std::cout << "Waiting for connections..." << std::endl;
    c = sizeof(struct sockaddr_in);
    while ((clientSocket = accept(serverSocket, (struct sockaddr *)&client, &c))) {
        std::cout << "Connection accepted." << std::endl;
        processClient(clientSocket);
        std::cout << "Connection closed." << std::endl;
    }


    // Cleanup
    closesocket(serverSocket);
    WSACleanup();
    return 0;
}
