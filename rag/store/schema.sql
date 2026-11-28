CREATE TABLE IF NOT EXISTS rag_document (
                                            id          BIGSERIAL PRIMARY KEY,
                                            title       TEXT NOT NULL,
                                            source_path TEXT NOT NULL,
                                            sha256      CHAR(64) NOT NULL UNIQUE,
    page_count  INT,
    created_at  TIMESTAMPTZ DEFAULT now()
    );

CREATE TABLE IF NOT EXISTS rag_chunk (
                                         id           BIGSERIAL PRIMARY KEY,
                                         document_id  BIGINT NOT NULL REFERENCES rag_document(id) ON DELETE CASCADE,
    strategy     TEXT NOT NULL,          -- 예: 'fixed_800_100'
    chunk_index  INT NOT NULL,
    section      TEXT NOT NULL DEFAULT 'body',  -- body | addendum(부칙) | table(별표) | form(별지)
    content      TEXT NOT NULL,
    page_start   INT, page_end INT,      -- 원문 위치
    char_start   INT, char_end INT,
    token_count  INT,
    embedding    vector(1536) NOT NULL,
    UNIQUE (document_id, strategy, chunk_index)
    );

-- 이미 만들어진 테이블에 section 컬럼 추가 (여러 번 실행해도 안전)
ALTER TABLE rag_chunk ADD COLUMN IF NOT EXISTS section TEXT NOT NULL DEFAULT 'body';

CREATE INDEX IF NOT EXISTS rag_chunk_embedding_hnsw
    ON rag_chunk USING hnsw (embedding vector_cosine_ops);