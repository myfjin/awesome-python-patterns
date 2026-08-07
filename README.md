# awesome-python-patterns

**Not a link list, and not idiom snippets — 99 runnable, run-gated, stdlib-only Python patterns.**

Every file in this repository:

- **runs** — `python3 patterns/<category>/<pattern>.py` executes a working demo/self-test, standard library only, no pip install, no network;
- **passed a run-gate** — executed end-to-end, per-pattern, logged (see [`gate_logs/`](gate_logs/)) before it was allowed in;
- **is real implementation** — data structures, distributed-systems machinery, resilience patterns — not toy pseudocode;
- **ships with its own doc** — every `<pattern>.py` has a `<pattern>.md` beside it: what it does, the guarantee its self-test actually asserts, and the checkable constraints, quoted from the code rather than described around it.

## Quick start

```bash
git clone https://github.com/myfjin/awesome-python-patterns
cd awesome-python-patterns
python3 patterns/distributed/raft_consensus.py     # watch a Raft cluster elect a leader
python3 patterns/data_structures/red_black_tree.py # watch a red-black tree stay balanced
python3 tools/run_gate.py                          # run the whole gate yourself
cat patterns/data_structures/bloom_filter.md       # the doc that ships beside every pattern
```

## The patterns

### Data Structures (18)

| Pattern | What it is | Doc |
|---|---|---|
| [`avl_tree`](patterns/data_structures/avl_tree.py) | AVL Tree Implementation | [md](patterns/data_structures/avl_tree.md) |
| [`binary_indexed_tree`](patterns/data_structures/binary_indexed_tree.py) | Binary Indexed Tree | [md](patterns/data_structures/binary_indexed_tree.md) |
| [`bloom_filter`](patterns/data_structures/bloom_filter.py) | Bloom Filter | [md](patterns/data_structures/bloom_filter.md) |
| [`fenwick_tree`](patterns/data_structures/fenwick_tree.py) | Fenwick Tree (Binary Indexed Tree) implementation with comprehensive functionality. | [md](patterns/data_structures/fenwick_tree.md) |
| [`interval_tree`](patterns/data_structures/interval_tree.py) | Interval Tree | [md](patterns/data_structures/interval_tree.md) |
| [`kd_tree`](patterns/data_structures/kd_tree.py) | A complete k-d tree implementation for 2D points with insert, nearest neighbor, | [md](patterns/data_structures/kd_tree.md) |
| [`merkle_tree`](patterns/data_structures/merkle_tree.py) | A simple Merkle tree implementation using SHA-256 hashing. | [md](patterns/data_structures/merkle_tree.md) |
| [`ordered_map`](patterns/data_structures/ordered_map.py) | Ordered Map | [md](patterns/data_structures/ordered_map.md) |
| [`persistent_deque`](patterns/data_structures/persistent_deque.py) | Persistent Deque | [md](patterns/data_structures/persistent_deque.md) |
| [`priority_task_scheduler`](patterns/data_structures/priority_task_scheduler.py) | Priority Queue Scheduler Module | [md](patterns/data_structures/priority_task_scheduler.md) |
| [`radix_tree`](patterns/data_structures/radix_tree.py) | Radix Tree | [md](patterns/data_structures/radix_tree.md) |
| [`red_black_tree`](patterns/data_structures/red_black_tree.py) | Red Black Tree | [md](patterns/data_structures/red_black_tree.md) |
| [`segment_tree`](patterns/data_structures/segment_tree.py) | Segment Tree | [md](patterns/data_structures/segment_tree.md) |
| [`skip_list`](patterns/data_structures/skip_list.py) | Skip List | [md](patterns/data_structures/skip_list.md) |
| [`suffix_array`](patterns/data_structures/suffix_array.py) | Suffix Array | [md](patterns/data_structures/suffix_array.md) |
| [`treap`](patterns/data_structures/treap.py) | Treap | [md](patterns/data_structures/treap.md) |
| [`trie`](patterns/data_structures/trie.py) | Trie (Prefix Tree) implementation with autocomplete functionality. | [md](patterns/data_structures/trie.md) |
| [`union_find`](patterns/data_structures/union_find.py) | Union Find | [md](patterns/data_structures/union_find.md) |
### Monitoring & Observability (12)

| Pattern | What it is | Doc |
|---|---|---|
| [`alert_manager`](patterns/monitoring/alert_manager.py) | Alert Manager | [md](patterns/monitoring/alert_manager.md) |
| [`event_logger`](patterns/monitoring/event_logger.py) | Structured event logger with rotation capabilities. | [md](patterns/monitoring/event_logger.md) |
| [`log_pattern_matcher`](patterns/monitoring/log_pattern_matcher.py) | Log Pattern Matcher | [md](patterns/monitoring/log_pattern_matcher.md) |
| [`metric_aggregation_engine`](patterns/monitoring/metric_aggregation_engine.py) | Metric Aggregation Engine | [md](patterns/monitoring/metric_aggregation_engine.md) |
| [`metric_aggregator`](patterns/monitoring/metric_aggregator.py) | Metric aggregator with tags for counters, gauges, and histograms. | [md](patterns/monitoring/metric_aggregator.md) |
| [`metrics_formatter`](patterns/monitoring/metrics_formatter.py) | Metrics Formatter | [md](patterns/monitoring/metrics_formatter.md) |
| [`time_series_db`](patterns/monitoring/time_series_db.py) | In-memory time-series database module with support for insertion, querying, | [md](patterns/monitoring/time_series_db.md) |
| [`timer_stack`](patterns/monitoring/timer_stack.py) | Timer Stack | [md](patterns/monitoring/timer_stack.md) |
| [`trace_collector`](patterns/monitoring/trace_collector.py) | Trace Collector | [md](patterns/monitoring/trace_collector.md) |
| [`trace_sampler`](patterns/monitoring/trace_sampler.py) | Distributed Tracing Sampler Module | [md](patterns/monitoring/trace_sampler.md) |
| [`trace_span_collector`](patterns/monitoring/trace_span_collector.py) | Distributed Tracing Span Collector Module | [md](patterns/monitoring/trace_span_collector.md) |
| [`window_sampler`](patterns/monitoring/window_sampler.py) | Anomaly Detection Sampler Module | [md](patterns/monitoring/window_sampler.md) |
### Performance (11)

| Pattern | What it is | Doc |
|---|---|---|
| [`batch_controller`](patterns/performance/batch_controller.py) | Adaptive Batch Size Controller | [md](patterns/performance/batch_controller.md) |
| [`budget_allocator`](patterns/performance/budget_allocator.py) | Request Collapser Module | [md](patterns/performance/budget_allocator.md) |
| [`free_list_allocator`](patterns/performance/free_list_allocator.py) | Free List Allocator | [md](patterns/performance/free_list_allocator.md) |
| [`hyperloglog`](patterns/performance/hyperloglog.py) | HyperLogLog probabilistic cardinality estimator implementation. | [md](patterns/performance/hyperloglog.md) |
| [`job_scheduler`](patterns/performance/job_scheduler.py) | A simple job scheduler with cron-like expressions. | [md](patterns/performance/job_scheduler.md) |
| [`lru_cache`](patterns/performance/lru_cache.py) | Lru Cache | [md](patterns/performance/lru_cache.md) |
| [`object_pool_allocator`](patterns/performance/object_pool_allocator.py) | Object Pool Allocator | [md](patterns/performance/object_pool_allocator.md) |
| [`resource_budget_allocator`](patterns/performance/resource_budget_allocator.py) | Resource Budget Allocator Module | [md](patterns/performance/resource_budget_allocator.md) |
| [`rw_lock`](patterns/performance/rw_lock.py) | Rw Lock | [md](patterns/performance/rw_lock.md) |
| [`token_bucket`](patterns/performance/token_bucket.py) | Token Bucket | [md](patterns/performance/token_bucket.md) |
| [`work_stealing_queue`](patterns/performance/work_stealing_queue.py) | Work-Stealing Queue Implementation | [md](patterns/performance/work_stealing_queue.md) |
### Distributed Systems (9)

| Pattern | What it is | Doc |
|---|---|---|
| [`consistent_hash_ring`](patterns/distributed/consistent_hash_ring.py) | Consistent Hash Ring Implementation | [md](patterns/distributed/consistent_hash_ring.md) |
| [`crdt_sets`](patterns/distributed/crdt_sets.py) | CRDT Sets Implementation | [md](patterns/distributed/crdt_sets.md) |
| [`distributed_lock_manager`](patterns/distributed/distributed_lock_manager.py) | Distributed Lock Manager | [md](patterns/distributed/distributed_lock_manager.md) |
| [`g_counter_crdt`](patterns/distributed/g_counter_crdt.py) | Distributed Counter Implementation | [md](patterns/distributed/g_counter_crdt.md) |
| [`gossip_protocol`](patterns/distributed/gossip_protocol.py) | Gossip Protocol Membership List Implementation | [md](patterns/distributed/gossip_protocol.md) |
| [`quorum_consensus`](patterns/distributed/quorum_consensus.py) | Quorum consensus simulator module. | [md](patterns/distributed/quorum_consensus.md) |
| [`raft_consensus`](patterns/distributed/raft_consensus.py) | Raft Consensus Algorithm Implementation | [md](patterns/distributed/raft_consensus.md) |
| [`service_registry`](patterns/distributed/service_registry.py) | Service Registry | [md](patterns/distributed/service_registry.md) |
| [`vector_clock`](patterns/distributed/vector_clock.py) | Vector Clock implementation for detecting causal relationships between events | [md](patterns/distributed/vector_clock.md) |
### Networking (9)

| Pattern | What it is | Doc |
|---|---|---|
| [`connection_pool`](patterns/networking/connection_pool.py) | Connection Manager with Pooling | [md](patterns/networking/connection_pool.md) |
| [`connection_pool_health_checks`](patterns/networking/connection_pool_health_checks.py) | Connection Pool with Health Checks Module | [md](patterns/networking/connection_pool_health_checks.md) |
| [`dns_cache`](patterns/networking/dns_cache.py) | Dns Cache | [md](patterns/networking/dns_cache.md) |
| [`http_retry_client`](patterns/networking/http_retry_client.py) | HTTP Client with Retry, Backoff, and Circuit Breaker Support | [md](patterns/networking/http_retry_client.md) |
| [`http_router`](patterns/networking/http_router.py) | HTTP Request Multiplexer Module | [md](patterns/networking/http_router.md) |
| [`packet_parser`](patterns/networking/packet_parser.py) | Packet Parser | [md](patterns/networking/packet_parser.md) |
| [`rate_limiter`](patterns/networking/rate_limiter.py) | Rate Limiter | [md](patterns/networking/rate_limiter.md) |
| [`rtt_estimator`](patterns/networking/rtt_estimator.py) | Round-trip time estimator module with EWMA smoothing and timeout calculation. | [md](patterns/networking/rtt_estimator.md) |
| [`url_router`](patterns/networking/url_router.py) | Url Router | [md](patterns/networking/url_router.md) |
### Algorithms & Reasoning (9)

| Pattern | What it is | Doc |
|---|---|---|
| [`astar_pathfinding`](patterns/reasoning/astar_pathfinding.py) | A* Pathfinding Algorithm Implementation | [md](patterns/reasoning/astar_pathfinding.md) |
| [`bayesian_network`](patterns/reasoning/bayesian_network.py) | Bayesian Belief Network Implementation | [md](patterns/reasoning/bayesian_network.md) |
| [`csp_solver`](patterns/reasoning/csp_solver.py) | Constraint Satisfaction Problem (CSP) Solver Module | [md](patterns/reasoning/csp_solver.md) |
| [`decision_tree`](patterns/reasoning/decision_tree.py) | Simple Decision Tree Classifier | [md](patterns/reasoning/decision_tree.md) |
| [`dependency_graph`](patterns/reasoning/dependency_graph.py) | Dependency Graph Resolver - Topological Sort Implementation | [md](patterns/reasoning/dependency_graph.md) |
| [`expression_evaluator`](patterns/reasoning/expression_evaluator.py) | Simple Expression Evaluator with Variables | [md](patterns/reasoning/expression_evaluator.md) |
| [`minimax_game_search`](patterns/reasoning/minimax_game_search.py) | A complete minimax game solver with alpha-beta pruning and depth limiting. | [md](patterns/reasoning/minimax_game_search.md) |
| [`rule_engine`](patterns/reasoning/rule_engine.py) | Rule-based inference engine with forward chaining and conflict resolution. | [md](patterns/reasoning/rule_engine.md) |
| [`sat_solver`](patterns/reasoning/sat_solver.py) | Sat Solver | [md](patterns/reasoning/sat_solver.md) |
### I/O & Parsing (8)

| Pattern | What it is | Doc |
|---|---|---|
| [`arg_parser`](patterns/io/arg_parser.py) | Arg Parser | [md](patterns/io/arg_parser.md) |
| [`chunked_reader`](patterns/io/chunked_reader.py) | Line-delimited file parser with chunked reads. | [md](patterns/io/chunked_reader.md) |
| [`csv_to_json`](patterns/io/csv_to_json.py) | CSV to JSON converter module with type inference, nested key support, and streaming. | [md](patterns/io/csv_to_json.md) |
| [`csv_validator`](patterns/io/csv_validator.py) | CSV Validator and Transformer Module | [md](patterns/io/csv_validator.md) |
| [`diff_engine`](patterns/io/diff_engine.py) | A simple diff engine for text comparison. | [md](patterns/io/diff_engine.md) |
| [`ini_parser`](patterns/io/ini_parser.py) | Simple INI file parser module. | [md](patterns/io/ini_parser.md) |
| [`log_parser`](patterns/io/log_parser.py) | JSON Schema Validator Module | [md](patterns/io/log_parser.md) |
| [`template_engine`](patterns/io/template_engine.py) | Template Engine | [md](patterns/io/template_engine.md) |
### Architecture (7)

| Pattern | What it is | Doc |
|---|---|---|
| [`cqrs_bus`](patterns/architecture/cqrs_bus.py) | Simple CQRS Command/Query Splitter Module | [md](patterns/architecture/cqrs_bus.md) |
| [`event_bus`](patterns/architecture/event_bus.py) | Event Bus with Typed Channels | [md](patterns/architecture/event_bus.md) |
| [`event_sourcing_store`](patterns/architecture/event_sourcing_store.py) | Event Sourcing Store Implementation | [md](patterns/architecture/event_sourcing_store.md) |
| [`message_encoder`](patterns/architecture/message_encoder.py) | Message Format Encoder/Decoder Module | [md](patterns/architecture/message_encoder.md) |
| [`plugin_registry`](patterns/architecture/plugin_registry.py) | Plugin registry with lazy loading, dependency management, and entry point discovery. | [md](patterns/architecture/plugin_registry.md) |
| [`saga_coordinator`](patterns/architecture/saga_coordinator.py) | Saga Pattern Coordinator Module | [md](patterns/architecture/saga_coordinator.md) |
| [`state_machine`](patterns/architecture/state_machine.py) | Simple State Machine Engine | [md](patterns/architecture/state_machine.md) |
### Async & Concurrency (5)

| Pattern | What it is | Doc |
|---|---|---|
| [`async_task_queue`](patterns/async/async_task_queue.py) | Async Task Queue with Priority and Retries | [md](patterns/async/async_task_queue.md) |
| [`cancellable_task_group`](patterns/async/cancellable_task_group.py) | Async task group implementation with cancellation support. | [md](patterns/async/cancellable_task_group.md) |
| [`priority_queue_scheduler`](patterns/async/priority_queue_scheduler.py) | Priority Queue with Deadline Scheduling Module | [md](patterns/async/priority_queue_scheduler.md) |
| [`pubsub_broker`](patterns/async/pubsub_broker.py) | A simple pub-sub message broker implementation with wildcard topic matching. | [md](patterns/async/pubsub_broker.md) |
| [`reactive_signals`](patterns/async/reactive_signals.py) | Reactive Signals | [md](patterns/async/reactive_signals.md) |
### Resilience (4)

| Pattern | What it is | Doc |
|---|---|---|
| [`bulkhead_isolator`](patterns/resilience/bulkhead_isolator.py) | Bulkhead Pattern Isolator Module | [md](patterns/resilience/bulkhead_isolator.md) |
| [`circuit_breaker`](patterns/resilience/circuit_breaker.py) | Circuit Breaker | [md](patterns/resilience/circuit_breaker.md) |
| [`dead_letter_queue`](patterns/resilience/dead_letter_queue.py) | Dead Letter Queue Handler Module | [md](patterns/resilience/dead_letter_queue.md) |
| [`timeout_guard`](patterns/resilience/timeout_guard.py) | Timeout Guard | [md](patterns/resilience/timeout_guard.md) |
### Persistence (3)

| Pattern | What it is | Doc |
|---|---|---|
| [`lsm_tree`](patterns/persistence/lsm_tree.py) | LSM-Tree Engine Implementation | [md](patterns/persistence/lsm_tree.md) |
| [`segmented_wal`](patterns/persistence/segmented_wal.py) | Write-Ahead Log (WAL) implementation for durable transaction logging. | [md](patterns/persistence/segmented_wal.md) |
| [`write_ahead_log`](patterns/persistence/write_ahead_log.py) | Write-Ahead Log (WAL) implementation for data durability and crash recovery. | [md](patterns/persistence/write_ahead_log.md) |
### Security (3)

| Pattern | What it is | Doc |
|---|---|---|
| [`capability_access`](patterns/security/capability_access.py) | Capability-Based Access Control System | [md](patterns/security/capability_access.md) |
| [`hotp_totp`](patterns/security/hotp_totp.py) | Time-Based One-Time Password (TOTP) generator and validator. | [md](patterns/security/hotp_totp.md) |
| [`secure_envelope`](patterns/security/secure_envelope.py) | Secure Envelope Module | [md](patterns/security/secure_envelope.md) |
### Vision (1)

| Pattern | What it is | Doc |
|---|---|---|
| [`image_stats`](patterns/vision/image_stats.py) | Histogram-based image contrast stretcher module. | [md](patterns/vision/image_stats.md) |

## Quality bar

"Run-gated" means: we do not claim a pattern works — we run it, on the commit that ships it,
and keep the log. The gate script ships in this repo — one command lets you re-verify every claim yourself — and CI re-runs it on every push. If a pattern
is listed here, it executed cleanly with a 90-second timeout on the day of the commit.

### Two verification instruments (which one you're holding)

This free sample's verifier is **`tools/run_gate.py`** — it re-runs all 99 patterns in this
repo and is the command to use here. The **full AURA Pattern Library** (1,024 patterns / 1,500
files across Python, C++, Go, Rust, R and JavaScript) has a second, library-wide instrument,
**`tools/census.py`**, which sweeps every file for run-validity, real assertions, and
determinism (3 runs, byte-identical output) and reconciles the counts against the signed
catalog. `census.py` ships with the full library, not with this sample — if an email or doc
pointed you at it, on this repo the equivalent command is `python3 tools/run_gate.py`.
Full-library access (including `census.py` and its reproducible census results) is available
on request.

## Provenance — stated honestly

These patterns were machine-harvested from **qwen3-coder:480b** (Apache 2.0, via Ollama cloud),
then human-curated: de-duplicated, categorized, policy-checked (stdlib-only), defect-fixed, and
run-gated per file. `MANIFEST.json` maps every pattern to its harvest session, its checksum, and the checksum of its doc — all 198 hashes regenerated and verified against the files on 2026-08-07.
We think the honest description of this collection is: AI-generated, human-verified.

## C++ twins — available now

Every pattern in this repo has a modern C++17 twin — compiled and self-tested on
macOS (ARM64) and Linux (x86-64), delivered side-by-side with its Python original,
verification logs included. The free tier is this repo, complete, forever.

**[Get the C++ Twins →](https://ihladkyi.gumroad.com/l/cpp-twins)** — $29, all 99 patterns, free updates for life.

## License

MIT — see [LICENSE](LICENSE).
