import json
from collections import deque
from typing import Any, Dict, List, Set


def compute_execution_order(workflow: Dict[str, Any]) -> List[str]:
    """
    Parses a JSON workflow graph and returns a deterministic, 
    topologically sorted list of node IDs using Kahn's Algorithm.
    
    Raises:
        ValueError: If a cyclic dependency (loop) is detected in the graph.
    """
    nodes: List[Dict[str, Any]] = workflow.get("nodes", [])
    edges: List[Dict[str, Any]] = workflow.get("edges", [])

    
    node_ids: Set[str] = {node["id"] for node in nodes}
    
    
    adj_list: Dict[str, List[str]] = {node_id: [] for node_id in node_ids}
    in_degree: Dict[str, int] = {node_id: 0 for node_id in node_ids}

    # Populate the graph structure from edges
    for edge in edges:
        source = edge["source"]
        target = edge["target"]
        
        
        if source in adj_list and target in in_degree:
            adj_list[source].append(target)
            in_degree[target] += 1
        else:
            raise ValueError(f"Edge references missing node: {source} -> {target}")

   
    queue = deque(sorted([node_id for node_id in node_ids if in_degree[node_id] == 0]))
    
    execution_order: List[str] = []

    
    while queue:
        current_node = queue.popleft()
        execution_order.append(current_node)

       
        for neighbor in sorted(adj_list[current_node]):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    
    if len(execution_order) != len(node_ids):
        unprocessed_nodes = node_ids - set(execution_order)
        raise ValueError(
            f"Cyclic dependency detected! The engine cannot resolve an infinite loop. "
            f"Problematic nodes: {list(unprocessed_nodes)}"
        )

    return execution_order


if __name__ == "__main__":
    print("=" * 60)
    print(" ECOSYSTEM ENGINE: RUNTIME GRAPH PARSER TEST ")
    print("=" * 60)

    
    valid_workflow = {
        "nodes": [
            {"id": "node_webhook_1", "type": "webhook"},
            {"id": "node_llm_1", "type": "llm_prompt"},
            {"id": "node_email_1", "type": "http_request"}
        ],
        "edges": [
            {"source": "node_webhook_1", "target": "node_llm_1"},
            {"source": "node_llm_1", "target": "node_email_1"}
        ]
    }

    print("\n[Test 1] Parsing Valid Linear Graph...")
    try:
        order = compute_execution_order(valid_workflow)
        print(f" SUCCESS: Execution order resolved deterministically:")
        print(" ➔ ".join(order))
    except ValueError as e:
        print(f"❌ FAILED: {e}")

    
    cyclic_workflow = {
        "nodes": [
            {"id": "node_webhook_2", "type": "webhook"},
            {"id": "node_llm_2", "type": "llm_prompt"},
            {"id": "node_logic_2", "type": "text_if_else"}
        ],
        "edges": [
            {"source": "node_webhook_2", "target": "node_llm_2"},
            {"source": "node_llm_2", "target": "node_logic_2"},
            {"source": "node_logic_2", "target": "node_llm_2"}  # The Loop
        ]
    }

    print("\n[Test 2] Parsing Cyclic Graph (Simulating Loop Abuse)...")
    try:
        order = compute_execution_order(cyclic_workflow)
        print(f"❌ FAILED: Engine allowed a cyclic graph! Order: {order}")
    except ValueError as e:
        print(f" SUCCESS: Engine successfully caught the infinite loop.")
        print(f"   Error Message: {e}")
        
    print("\n" + "=" * 60)