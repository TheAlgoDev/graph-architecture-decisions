"""Compare answers from SQLite and RDFLib over a fixed synthetic fixture."""
from pathlib import Path
import json
import sqlite3
from rdflib import Graph

ROOT = Path(__file__).resolve().parent

def main():
    rows = json.loads((ROOT / 'accepted.json').read_text())
    if not rows:
        raise ValueError('The accepted-record fixture must not be empty.')
    db = sqlite3.connect(':memory:')
    db.executescript('CREATE TABLE assets(asset_id TEXT PRIMARY KEY, site TEXT NOT NULL, status TEXT NOT NULL); CREATE TABLE source_records(source TEXT, record_id TEXT, asset_id TEXT, PRIMARY KEY(source,record_id));')
    for row in rows:
        old = db.execute('SELECT site,status FROM assets WHERE asset_id=?',(row['asset_id'],)).fetchone()
        if old and old != (row['site'],row['status']):
            raise ValueError('Conflicting asset attributes require a mapping decision.')
        db.execute('INSERT OR IGNORE INTO assets VALUES(?,?,?)',(row['asset_id'],row['site'],row['status']))
        db.execute('INSERT INTO source_records VALUES(?,?,?)',(row['source'],row['record_id'],row['asset_id']))
    graph = Graph().parse(ROOT / 'mapped.ttl')
    sql_assets = [list(r) for r in db.execute((ROOT / 'operational-assets.sql').read_text())]
    rdf_assets = [[str(r.assetId),str(r.site).rsplit('/',1)[-1]] for r in graph.query((ROOT / 'operational-assets.rq').read_text())]
    sql_records = [r[0] for r in db.execute((ROOT / 'asset-provenance.sql').read_text())]
    rdf_records = [str(r.record).split('/record/',1)[1] for r in graph.query((ROOT / 'asset-provenance.rq').read_text())]
    if sql_assets != rdf_assets or sql_assets != [['A-100','north'],['A-300','south']]:
        raise AssertionError('Operational-asset results diverged from expected answers.')
    if sql_records != rdf_records or sql_records != ['erp/E1','maintenance/M1']:
        raise AssertionError('Source-record results diverged from expected answers.')
    decisions = json.loads((ROOT / 'decisions.json').read_text())
    for decision in decisions:
        if not all(decision.get(k) for k in ['id','context','decision','evidence','tradeoffs','revisit_when','not_measured']):
            raise ValueError('Decision record is missing required rationale or limits.')
    report = {'query_patterns':2,'patterns_with_equal_expected_answers':2,
              'operational_assets':sql_assets,'A-100_source_records':sql_records,
              'performance_comparison':'not measured'}
    out = ROOT / 'actual'
    out.mkdir(exist_ok=True)
    (out / 'comparison.json').write_text(json.dumps(report, indent=2) + '\n')
    db.close()
    print(json.dumps(report))

if __name__ == '__main__':
    main()
