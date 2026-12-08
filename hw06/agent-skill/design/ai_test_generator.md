# AI test-generator: diagram and pseudocode
- **Mã Dot:**
```
digraph G {
 graph [rankdir=TB, bgcolor="white", pad=.35, nodesep=.35, ranksep=.35, fontname="DejaVu Sans", label="AI TEST-GENERATOR | Human-in-the-loop workflow", labelloc=t, fontsize=22];
 node [shape=box, style="rounded,filled", fillcolor="#e6f0ff", color="#3867a5", fontname="DejaVu Sans", fontsize=12, margin=".18,.12"];
 edge [fontname="DejaVu Sans", fontsize=10, color="#52647a"];
 start [label="Start: one FR + explicit method / endpoints", shape=oval];
 input [label="Read api_specification.md + README.md\nREADME = oracle; no source code"];
 a [label="1  Analysis | 01_analysis.md"];
 b [label="2  Domain | EP + BVA"];
 c [label="3  State | business rules"];
 d [label="4  Security | applicable SEC requirements"];
 e [label="5  Schema | response assertions"];
 f [label="6  Summary | deduplicate, IDs, quota"];
 audit [label="Human audit (outside skill)\nLabel / correct / extend; save audited file", fillcolor="#fff1cc",color="#b7791f"];
 ex [label="Separate export command + audited file?",shape=diamond,fillcolor="#fff1cc",color="#b7791f"];
 g [label="7  Export | eligible cases, PRE, assertions\n07_items.json -> merge_folder.js"];
 merge [label="Merge successful?",shape=diamond,fillcolor="#fff1cc",color="#b7791f"];
 run [label="Export approved + separate run command?",shape=diamond,fillcolor="#fff1cc",color="#b7791f"];
 health [label="Backend reachable?",shape=diamond,fillcolor="#fff1cc",color="#b7791f"];
 reset [label="User confirms reset status",fillcolor="#fff1cc",color="#b7791f"];
 h [label="8  Run | Newman -> summarize_run.js\nReport results and suspected causes"];
 reg [label="Propose regression after run approval"];
 rg [label="Regression list approved?",shape=diamond,fillcolor="#fff1cc",color="#b7791f"];
 end [label="Write regression_FR0x.txt",shape=oval];
 stop [label="Stop / report blocker / await user",shape=oval,fillcolor="#f1f5f9",color="#64748b"];
 start->input->a->b->c->d->e->f->audit->ex;
 ex->g [label="Yes"]; ex->stop [label="No"];
 g->merge; merge->g [label="No: fix items"]; merge->run [label="Yes"];
 run->health [label="Yes"]; run->stop [label="No"];
 health->reset [label="Yes"]; health->stop [label="No"];
 reset->h->reg->rg; rg->reg [label="Revise"]; rg->end [label="Yes"];
 subgraph cluster_gate { label="Mandatory gate after EACH stage 1-8"; fontname="DejaVu Sans"; fontsize=13; color="#b7791f"; style="rounded,dashed";
 save [label="Save stage file + prompt log"];
 review [label="Human review",shape=diamond,fillcolor="#fff1cc",color="#b7791f"];
 revise [label="Edit / remove in current stage",fillcolor="#fff1cc",color="#b7791f"];
 approve [label="Record approval; freeze file\nResume next allowed action in new turn",fillcolor="#fff1cc",color="#b7791f"];
 save->review; review->revise [label="Edit / remove"]; revise->save; review->approve [label="Approve"];
 }
 {rank=same; a;save;} a->save [style=dashed,label="Gate applies to all stages",constraint=false];
}
```

## Pseudocode

```python
"""Design pseudocode, not a runnable test generator. One FR per session.
All wait_* operations suspend the current turn and resume on user input.
"""

STAGES = ('analysis', 'domain', 'state', 'security', 'schema', 'summary')
QUOTA = {'domain': 14, 'state': 6, 'security': 10, 'schema': 5}


def review(stage, artifact):
    while True:
        save_stage_file(stage, artifact)
        append_prompt_log(stage, artifact)
        show_summary(artifact)
        decision = wait_for_user('Duyệt / Sửa / Bỏ test nào?')
        if decision.is_approval:
            record_verbatim_approval(artifact, decision)
            return artifact
        artifact = revise_current_stage(artifact, decision)
        if stage == 'export':
            rebuild_items_and_merge_with_script(artifact)
        record_verbatim_feedback(artifact, decision)


def generate(fr, endpoints):
    require_explicit_fr_methods_paths(fr, endpoints)
    spec, readme = read_only('api_specification.md', 'README.md')
    approved = {}
    for stage in STAGES:
        draft = ai_generate(stage, fr, endpoints, spec, readme,
                            approved, quota=QUOTA, oracle='README')
        # Ground expectations in requirements; record GAPs and HTTP conventions.
        # Summary deduplicates stages 2-5, assigns official IDs and checks quota.
        approved[stage] = review(stage, draft)
    return  # Stop: human audits independently and invokes export separately.


def export(fr):
    audited = require_audited_file(fr)  # Never substitute 06_summary.md.
    if audited is None:
        return report_blocker('Missing audited file')
    cases = select_valid_incomplete_and_extensions(audited)
    items = build_postman_items(cases, self_contained_preconditions=True)
    while True:
        save_07_items_json(fr, items)
        result = run_merge_folder_js(fr)  # Only allowed collection writer.
        if result.ok:
            break
        items = correct_items(items, result.errors)
    report = build_export_report(cases, audited, result)
    review('export', report)
    return  # Wait for separate run command.


def run(fr):
    if not export_is_approved(fr):
        return report_blocker('Export not approved')
    if not get_products_health_check():
        return report_blocker('User must start backend manually')
    reset = wait_for_user('Đã khởi động lại backend để reset dữ liệu chưa?')
    results = run_newman_ps1(fr, optional_data_file(fr))
    summary = run_summarize_run_js(results, prefix=f'TC-{fr}')
    report = build_run_report(summary, reset, classify_failures_as_suspicions=True)
    review('run', report)
    # No automatic changes to audited cases or issue creation.
    candidates = select_tests_with_all_requests_passing(results)
    candidates = remove_unresolved_variable_dependencies(candidates)
    while True:
        show_regression_proposal(candidates)
        decision = wait_for_user('Duyệt / Sửa danh sách regression?')
        if decision.is_approval:
            write_regression_file(fr, candidates)
            record_regression_approval(report, decision)
            return
        candidates = revise_proposal(candidates, decision)
```
