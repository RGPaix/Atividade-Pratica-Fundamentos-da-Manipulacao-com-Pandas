import pandas as pd

csv_data = """Nome,Departamento,Salario,Anos_Empresa
Ana,Marketing,6000,5
Bruno,Vendas,8500,8
Carlos,TI,9000,10
Diana,Marketing,7200,4
Eduardo,TI,11000,12
Fernanda,Vendas,7800,6
"""
with open('funcionarios.csv', 'w') as f:
    f.write(csv_data)

df_funcionarios = pd.read_csv('funcionarios.csv')
print("\nDataFrame carregado de CSV:")
print(df_funcionarios)

# Exploração Inicial
print("Número de linhas e colunas:")
print(df_funcionarios.shape)

print("\nTipo de dado da coluna Salario:")
print(df_funcionarios['Salario'].dtype)

print("\nHá valores faltantes?")
print(df_funcionarios.isnull().sum())

# Seleção de Colunas
print("\nColuna Nome:")
print(df_funcionarios['Nome'])

print("\nColunas Departamento e Salario:")
print(df_funcionarios[['Departamento', 'Salario']])

# Resumo Estatístico
print("\nResumo estatístico das colunas numéricas:")
print(df_funcionarios.describe())

print("\nMédia de anos na empresa:")
print(df_funcionarios['Anos_Empresa'].mean())

# Filtragem de Dados
print("\nFuncionários com mais de 7 anos de empresa:")
print(df_funcionarios[df_funcionarios['Anos_Empresa'] > 7])
