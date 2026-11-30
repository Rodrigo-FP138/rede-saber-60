"""Respostas padrão da API, no mesmo formato do projeto de referência."""

SUCCESS_REQUEST = {
    "status": 200,
    "status_code": 200,
    "message": "Requisição bem-sucedida.",
}

SUCCESS_CREATED_ITEM = {
    "status": 201,
    "status_code": 201,
    "message": "Item criado com sucesso.",
}

SUCCESS_UPDATED_ITEM = {
    "status": 200,
    "status_code": 200,
    "message": "Item atualizado com sucesso.",
}

SUCCESS_DELETE_ITEM = {
    "status": 200,
    "status_code": 200,
    "message": "Item excluído com sucesso.",
}

ERROR_REQUIRED_FIELDS = {
    "status": 400,
    "status_code": 400,
    "message": "Campos obrigatórios inválidos ou ausentes.",
}

ERROR_CPF = {
    "status": 400,
    "status_code": 400,
    "message": "CPF inválido.",
}

ERROR_CPF_DUPLICADO = {
    "status": 409,
    "status_code": 409,
    "message": "CPF já cadastrado.",
}

ERROR_CONTENT_TYPE = {
    "status": 415,
    "status_code": 415,
    "message": "Content-Type deve ser application/json.",
}

ERROR_NOT_FOUND = {
    "status": 404,
    "status_code": 404,
    "message": "Nenhum item encontrado.",
}

ERROR_USUARIO_NAO_CRIANCA = {
    "status": 400,
    "status_code": 400,
    "message": "O usuário informado não é uma criança.",
}

ERROR_ESTADO_NAO_ATENDIDO = {
    "status": 400,
    "status_code": 400,
    "message": "O estado informado não é atendido.",
}

ERROR_NOT_DELETE = {
    "status": 400,
    "status_code": 400,
    "message": "Não foi possível excluir o item.",
}

ERROR_INTERNAL_SERVER_MODEL = {
    "status": 500,
    "status_code": 500,
    "message": "Erro interno na camada de dados.",
}

ERROR_INTERNAL_SERVER_SERVICES = {
    "status": 500,
    "status_code": 500,
    "message": "Erro interno na camada de serviço.",
}
