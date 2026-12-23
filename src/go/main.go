package main

import (
	"fmt"
	"os"
	"strings"
)

const demoText = "Chamado CH-2048 aberto; (CH-0007) concluído; XCH-2048, CH-20480 e CH-20A8 são inválidos."

func main() {
	text := demoText
	if len(os.Args) > 1 {
		text = strings.Join(os.Args[1:], " ")
	}

	codes := ExtractCodes(text)
	fmt.Printf("Texto: %s\n", text)
	if len(codes) == 0 {
		fmt.Println("Nenhum código válido encontrado.")
		return
	}

	fmt.Println("Códigos válidos:")
	for _, code := range codes {
		fmt.Printf("- %s\n", code)
	}
}
