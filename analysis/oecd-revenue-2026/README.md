# 한국의 세금, OECD 거울에 비추다

OECD (2026), *Revenue Statistics 2026: Convergence of Tax Revenues* (CC BY 4.0, https://doi.org/10.1787/a8a96038-en)를 한국 입장에서 읽은 분석.

- 보고서 PDF에서 `pdftotext -layout`으로 뽑은 본문(raw/rs2026.txt)과, 보고서가 안내하는 OECD 데이터 탐색기 자료
  (`OECD.CTP.TPS,DSD_REV_COMP_OECD@DF_RSOECD,2.0`, 약 450MB CSV)를 썼다. 두 원본은 저장소에 넣지 않았다.
- `slim_oecd.py rsoecd.csv oecd_slim.json`: 필요한 세목·단위·정부 부문만 남긴다.
- `build.py`: `tax_data.json`을 만든다(보고서 부록 표 2.A.1·2.A.2의 D-지수 포함).
- `tax.html`: 페이지(아티팩트 조각 형식, `tax_data.json`을 옆에 두고 연다).
