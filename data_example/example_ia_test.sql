--
-- PostgreSQL database dump
--

-- Dumped from database version 16.2
-- Dumped by pg_dump version 16.2

-- Started on 2025-05-13 19:50:01

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- TOC entry 19 (class 2615 OID 224106)
-- Name: test_ai; Type: SCHEMA; Schema: -; Owner: postgres
--

CREATE SCHEMA "test_ai";


ALTER SCHEMA "test_ai" OWNER TO postgres;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 410 (class 1259 OID 224151)
-- Name: connections; Type: TABLE; Schema: test_ai; Owner: postgres
--

CREATE TABLE "test_ai".connections (
    id integer NOT NULL,
    origin_name character varying,
    destine_name character varying,
    condition boolean
);


ALTER TABLE "test_ai".connections OWNER TO postgres;

--
-- TOC entry 409 (class 1259 OID 224150)
-- Name: connections_id_seq; Type: SEQUENCE; Schema: test_ai; Owner: postgres
--

CREATE SEQUENCE "test_ai".connections_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE "test_ai".connections_id_seq OWNER TO postgres;

--
-- TOC entry 6764 (class 0 OID 0)
-- Dependencies: 409
-- Name: connections_id_seq; Type: SEQUENCE OWNED BY; Schema: test_ai; Owner: postgres
--

ALTER SEQUENCE "test_ai".connections_id_seq OWNED BY "test_ai".connections.id;


--
-- TOC entry 402 (class 1259 OID 224108)
-- Name: descriptions; Type: TABLE; Schema: test_ai; Owner: postgres
--

CREATE TABLE "test_ai".descriptions (
    id integer NOT NULL,
    name character varying,
    content text,
    language character varying
);


ALTER TABLE "test_ai".descriptions OWNER TO postgres;

--
-- TOC entry 401 (class 1259 OID 224107)
-- Name: descriptions_id_seq; Type: SEQUENCE; Schema: test_ai; Owner: postgres
--

CREATE SEQUENCE "test_ai".descriptions_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE "test_ai".descriptions_id_seq OWNER TO postgres;

--
-- TOC entry 6765 (class 0 OID 0)
-- Dependencies: 401
-- Name: descriptions_id_seq; Type: SEQUENCE OWNED BY; Schema: test_ai; Owner: postgres
--

ALTER SEQUENCE "test_ai".descriptions_id_seq OWNED BY "test_ai".descriptions.id;


--
-- TOC entry 408 (class 1259 OID 224135)
-- Name: nodes; Type: TABLE; Schema: test_ai; Owner: postgres
--

CREATE TABLE "test_ai".nodes (
    id integer NOT NULL,
    name character varying NOT NULL,
    type character varying,
    "order" integer,
    prompt_id integer,
    expression character varying,
    active boolean
);


ALTER TABLE "test_ai".nodes OWNER TO postgres;

--
-- TOC entry 407 (class 1259 OID 224134)
-- Name: nodes_id_seq; Type: SEQUENCE; Schema: test_ai; Owner: postgres
--

CREATE SEQUENCE "test_ai".nodes_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE "test_ai".nodes_id_seq OWNER TO postgres;

--
-- TOC entry 6766 (class 0 OID 0)
-- Dependencies: 407
-- Name: nodes_id_seq; Type: SEQUENCE OWNED BY; Schema: test_ai; Owner: postgres
--

ALTER SEQUENCE "test_ai".nodes_id_seq OWNED BY "test_ai".nodes.id;


--
-- TOC entry 404 (class 1259 OID 224117)
-- Name: prompts; Type: TABLE; Schema: test_ai; Owner: postgres
--

CREATE TABLE "test_ai".prompts (
    id integer NOT NULL,
    prompt text NOT NULL,
    language character varying
);


ALTER TABLE "test_ai".prompts OWNER TO postgres;

--
-- TOC entry 403 (class 1259 OID 224116)
-- Name: prompts_id_seq; Type: SEQUENCE; Schema: test_ai; Owner: postgres
--

CREATE SEQUENCE "test_ai".prompts_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE "test_ai".prompts_id_seq OWNER TO postgres;

--
-- TOC entry 6767 (class 0 OID 0)
-- Dependencies: 403
-- Name: prompts_id_seq; Type: SEQUENCE OWNED BY; Schema: test_ai; Owner: postgres
--

ALTER SEQUENCE "test_ai".prompts_id_seq OWNED BY "test_ai".prompts.id;


--
-- TOC entry 406 (class 1259 OID 224126)
-- Name: validations; Type: TABLE; Schema: test_ai; Owner: postgres
--

CREATE TABLE "test_ai".validations (
    id integer NOT NULL,
    name character varying,
    rules text NOT NULL
);


ALTER TABLE "test_ai".validations OWNER TO postgres;

--
-- TOC entry 405 (class 1259 OID 224125)
-- Name: validations_id_seq; Type: SEQUENCE; Schema: test_ai; Owner: postgres
--

CREATE SEQUENCE "test_ai".validations_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE "test_ai".validations_id_seq OWNER TO postgres;

--
-- TOC entry 6768 (class 0 OID 0)
-- Dependencies: 405
-- Name: validations_id_seq; Type: SEQUENCE OWNED BY; Schema: test_ai; Owner: postgres
--

ALTER SEQUENCE "test_ai".validations_id_seq OWNED BY "test_ai".validations.id;


--
-- TOC entry 6569 (class 2604 OID 224154)
-- Name: connections id; Type: DEFAULT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".connections ALTER COLUMN id SET DEFAULT nextval('"test_ai".connections_id_seq'::regclass);


--
-- TOC entry 6565 (class 2604 OID 224111)
-- Name: descriptions id; Type: DEFAULT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".descriptions ALTER COLUMN id SET DEFAULT nextval('"test_ai".descriptions_id_seq'::regclass);


--
-- TOC entry 6568 (class 2604 OID 224138)
-- Name: nodes id; Type: DEFAULT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".nodes ALTER COLUMN id SET DEFAULT nextval('"test_ai".nodes_id_seq'::regclass);


--
-- TOC entry 6566 (class 2604 OID 224120)
-- Name: prompts id; Type: DEFAULT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".prompts ALTER COLUMN id SET DEFAULT nextval('"test_ai".prompts_id_seq'::regclass);


--
-- TOC entry 6567 (class 2604 OID 224129)
-- Name: validations id; Type: DEFAULT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".validations ALTER COLUMN id SET DEFAULT nextval('"test_ai".validations_id_seq'::regclass);


--
-- TOC entry 6758 (class 0 OID 224151)
-- Dependencies: 410
-- Data for Name: connections; Type: TABLE DATA; Schema: test_ai; Owner: postgres
--

COPY "test_ai".connections (id, origin_name, destine_name, condition) FROM stdin;
2	prompt_tipo_factura	llamada_tipo_factura	\N
3	extracion_de_texto	prompt_tipo_factura	\N
5	prompt_factura_A	\N	\N
1	\N	extracion_de_texto	\N
6	condicion_tipo_factura_B	\N	\N
4	llamada_tipo_factura	condicion_tipo_factura_A	t
\.


--
-- TOC entry 6750 (class 0 OID 224108)
-- Dependencies: 402
-- Data for Name: descriptions; Type: TABLE DATA; Schema: test_ai; Owner: postgres
--

COPY "test_ai".descriptions (id, name, content, language) FROM stdin;
1	tipo_factura	tipo de factura del texto extraido por un ocr	es
\.


--
-- TOC entry 6756 (class 0 OID 224135)
-- Dependencies: 408
-- Data for Name: nodes; Type: TABLE DATA; Schema: test_ai; Owner: postgres
--

COPY "test_ai".nodes (id, name, type, "order", prompt_id, expression, active) FROM stdin;
1	extracion_de_texto	extract_ocr	1	\N	\N	t
3	llamada_tipo_factura	llm	1	\N	\N	t
2	prompt_tipo_factura	prompt	1	1	\N	t
4	condicion_tipo_factura_A	condition	\N	\N	"prompt_factura_A" if data["last_response"] == "Factura A" else "condicion_tipo_factura_B"	t
5	prompt_factura_A	formating	1	\N	data["tipo_Factura"]=previous_state["last_response"]	\N
6	condicion_tipo_factura_B	formating	1	\N	data["message"]="el tipo de factura no es A"	\N
\.


--
-- TOC entry 6752 (class 0 OID 224117)
-- Dependencies: 404
-- Data for Name: prompts; Type: TABLE DATA; Schema: test_ai; Owner: postgres
--

COPY "test_ai".prompts (id, prompt, language) FROM stdin;
1	busca:\n{{descripcion.tipo_factura}}\ncon la validacion\n{{validacion.tipo_factura}}\nel texto es:\n{{estado.text_extracted}}\nen formato texto sin explicar nada solo el tipo de factura y nada mas	es
\.


--
-- TOC entry 6754 (class 0 OID 224126)
-- Dependencies: 406
-- Data for Name: validations; Type: TABLE DATA; Schema: test_ai; Owner: postgres
--

COPY "test_ai".validations (id, name, rules) FROM stdin;
1	tipo_factura	los posibles tipos son:\nFactura A , Factura B, Factura C , Factura M, Ticket A, Ticket B, Ticket C, Nota de Credito A, Nota de Debito A ,\nsi no es ninguno de los anteriores es un Comprobante Comun
\.


--
-- TOC entry 6769 (class 0 OID 0)
-- Dependencies: 409
-- Name: connections_id_seq; Type: SEQUENCE SET; Schema: test_ai; Owner: postgres
--

SELECT pg_catalog.setval('"test_ai".connections_id_seq', 6, true);


--
-- TOC entry 6770 (class 0 OID 0)
-- Dependencies: 401
-- Name: descriptions_id_seq; Type: SEQUENCE SET; Schema: test_ai; Owner: postgres
--

SELECT pg_catalog.setval('"test_ai".descriptions_id_seq', 1, true);


--
-- TOC entry 6771 (class 0 OID 0)
-- Dependencies: 407
-- Name: nodes_id_seq; Type: SEQUENCE SET; Schema: test_ai; Owner: postgres
--

SELECT pg_catalog.setval('"test_ai".nodes_id_seq', 6, true);


--
-- TOC entry 6772 (class 0 OID 0)
-- Dependencies: 403
-- Name: prompts_id_seq; Type: SEQUENCE SET; Schema: test_ai; Owner: postgres
--

SELECT pg_catalog.setval('"test_ai".prompts_id_seq', 1, true);


--
-- TOC entry 6773 (class 0 OID 0)
-- Dependencies: 405
-- Name: validations_id_seq; Type: SEQUENCE SET; Schema: test_ai; Owner: postgres
--

SELECT pg_catalog.setval('"test_ai".validations_id_seq', 1, true);


--
-- TOC entry 6581 (class 2606 OID 224158)
-- Name: connections connections_pkey; Type: CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".connections
    ADD CONSTRAINT connections_pkey PRIMARY KEY (id);


--
-- TOC entry 6571 (class 2606 OID 224115)
-- Name: descriptions descriptions_pkey; Type: CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".descriptions
    ADD CONSTRAINT descriptions_pkey PRIMARY KEY (id);


--
-- TOC entry 6577 (class 2606 OID 224144)
-- Name: nodes nodes_name_key; Type: CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".nodes
    ADD CONSTRAINT nodes_name_key UNIQUE (name);


--
-- TOC entry 6579 (class 2606 OID 224142)
-- Name: nodes nodes_pkey; Type: CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".nodes
    ADD CONSTRAINT nodes_pkey PRIMARY KEY (id);


--
-- TOC entry 6573 (class 2606 OID 224124)
-- Name: prompts prompts_pkey; Type: CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".prompts
    ADD CONSTRAINT prompts_pkey PRIMARY KEY (id);


--
-- TOC entry 6575 (class 2606 OID 224133)
-- Name: validations validations_pkey; Type: CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".validations
    ADD CONSTRAINT validations_pkey PRIMARY KEY (id);


--
-- TOC entry 6583 (class 2606 OID 224164)
-- Name: connections connections_destine_name_fkey; Type: FK CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".connections
    ADD CONSTRAINT connections_destine_name_fkey FOREIGN KEY (destine_name) REFERENCES "test_ai".nodes(name);


--
-- TOC entry 6584 (class 2606 OID 224159)
-- Name: connections connections_origin_name_fkey; Type: FK CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".connections
    ADD CONSTRAINT connections_origin_name_fkey FOREIGN KEY (origin_name) REFERENCES "test_ai".nodes(name);


--
-- TOC entry 6582 (class 2606 OID 224145)
-- Name: nodes nodes_prompt_id_fkey; Type: FK CONSTRAINT; Schema: test_ai; Owner: postgres
--

ALTER TABLE ONLY "test_ai".nodes
    ADD CONSTRAINT nodes_prompt_id_fkey FOREIGN KEY (prompt_id) REFERENCES "test_ai".prompts(id);


-- Completed on 2025-05-13 19:50:01

--
-- PostgreSQL database dump complete
--

