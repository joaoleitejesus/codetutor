-- Cole isto no SQL Editor do Supabase e clique em Run.
create table if not exists tentativas (
    id bigint generated always as identity primary key,
    participante text not null,
    exercicio_id text not null,
    assunto text not null,
    nivel integer not null,
    tentativa integer not null,
    correta integer not null,
    finalizado integer not null,
    data_hora text not null
);

-- Trava o acesso público: só a chave secreta (service_role) do app consegue ler e gravar.
alter table tentativas enable row level security;
