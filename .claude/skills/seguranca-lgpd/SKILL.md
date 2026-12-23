---
name: seguranca-lgpd
description: Use para segurança, segredos, pseudonimização, LGPD e atendimento a solicitações de exclusão de titular no JSTechStore. Acione ao mexer em dados pessoais, credenciais ou workflows.
---

# Segurança e LGPD — JSTechStore

- **PII nunca em texto claro** no Bronze: pseudonimização com HMAC-SHA256 antes de gravar (`quality/lgpd/pseudonimizacao.py`); salt em `LGPD_HMAC_SALT`, nunca commitado. O valor `change_me_in_production` do `.env.example` é só placeholder.
- Cliente único identificado por `cpf_hash`.
- **Exclusão de titular:** sempre `--dry-run` primeiro, depois `--execute`:
  `python quality/lgpd/exclusao_titular.py --cpf_hash <hash> --dry-run`
- Segredos: `.env`, chaves GCP e service accounts ficam fora do git; conferir `git diff --cached` antes de commitar.
- Credenciais de dev local (`jstechstore`/`jstechstore`) não valem para nenhum ambiente compartilhado.
- Ao criar ou alterar workflows: usar `secrets.*`, nunca imprimir valores em log, e preferir menor permissão possível.
- Dependências: manter `requirements.txt` atualizado e revisar pacotes novos.
