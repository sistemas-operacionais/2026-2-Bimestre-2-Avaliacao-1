#include <iostream>
#include <regex>
#include <string>
#include <vector>

using namespace std;

vector<string> extrairCodigos(const string& texto) {
    const regex padrao(R"((^|[^A-Za-z0-9])(CH-[0-9]{4})(?![A-Za-z0-9]))");
    vector<string> codigos;

    auto inicio = sregex_iterator(texto.begin(), texto.end(), padrao);
    auto fim = sregex_iterator();

    for (auto it = inicio; it != fim; ++it) {
        codigos.push_back((*it)[2].str());
    }

    return codigos;
}

int main() {
    vector<pair<string, vector<string>>> testes = {
        {"Chamado CH-2048 aberto", {"CH-2048"}},
        {"(CH-0007)", {"CH-0007"}},
        {"XCH-2048", {}},
        {"CH-20480", {}},
        {"CH-20A8", {}},
        {"", {}},
        {"CH-1234 no inicio", {"CH-1234"}},
        {"Finalizado: CH-9876", {"CH-9876"}},
        {"CH-1111, CH-2222 e CH-3333", {"CH-1111", "CH-2222", "CH-3333"}},
        {"A_CH-1234_B", {"CH-1234"}},
        {"CH-1234X", {}},
        {"CH-1234!", {"CH-1234"}},
        {"áCH-4321á", {"CH-4321"}}
    };

    bool todosPassaram = true;

    for (const auto& teste : testes) {
        vector<string> obtidos = extrairCodigos(teste.first);

        if (obtidos == teste.second) {
            cout << "PASSOU: " << teste.first << '\n';
        } else {
            cout << "FALHOU: " << teste.first << '\n';
            cout << "Esperado: ";
            for (const auto& codigo : teste.second) {
                cout << codigo << " ";
            }
            cout << "\nObtido: ";
            for (const auto& codigo : obtidos) {
                cout << codigo << " ";
            }
            cout << '\n';
            todosPassaram = false;
        }
    }

    if (todosPassaram) {
        cout << "\nTodos os testes passaram.\n";
    } else {
        cout << "\nExistem testes que falharam.\n";
    }

    return todosPassaram ? 0 : 1;
}
