# DersDeneme
Açık Kaynak Yazılım Geliştirme Dersi için oluşturulan deneme Repository

## Nexus Apex ajan ofisi (Claude Code)
Bu repoda Claude Code için **ARISTON** koordinatör ajanı ve alt ajanları kurulu:
- `CLAUDE.md`: koordinatörün kuralları (Claude Code otomatik okur)
- `.claude/agents/`: alt ajanlar · `.claude/commands/`: slash komutları · `.claude/skills/`: skill'ler
- `.claude/settings.json`: her push'tan önce `scripts/guard.py` ile kontrolleri çalıştırır
- `scripts/`, `evals/`: kontroller ve ajan testleri (`python3 scripts/check_all.py`)

Bu repo herkese açık olduğu için yalnızca iskelet var; özel kayıtlar (docs/, memory, data CSV'leri, site/) özel `nexus-apex-office` reposunda kalıyor.
