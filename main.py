def main():

    USUARIO_CORRETO = "admin"
    SENHA_CORRECTA = "12345"
    
    tentativas_maximas = 3
    
    print("=== SISTEMA DE LOGIN ===")
    
    for tentativa in range(tentativas_maximas):
        print(f"\nTentativa {tentativa + 1} de {tentativas_maximas}")
        
        usuario = input("Usuário: ")
        senha = input("Senha: ")
        
        if usuario == USUARIO_CORRETO and senha == SENHA_CORRECTA:
            print("\n" + "="*40)
            print("Login realizado com sucesso!")
            print(f"Bem-vindo, {usuario}!")
            print("="*40)
            return  
        else:
 
            tentativas_restantes = tentativas_maximas - (tentativa + 1)
            
            if tentativas_restantes > 0:
                print(f"Incorreto! Tentativas restantes: {tentativas_restantes}")
            else:
                print("Incorreto!")
    
    print("\n" + "="*40)
    print("TODAS AS TENTATIVAS FALHARAM!")
    print("="*40)
    
    for _ in range(3):
        print("ACESSO BLOQUEADO!")
    
    print("="*40)

if __name__ == "__main__":
    main()