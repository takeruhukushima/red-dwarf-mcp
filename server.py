from mcp.server.fastmcp import FastMCP
from reddwarf.data_loader import Loader
from reddwarf.utils.statements import process_statements
from reddwarf.implementations.agora import run_pipeline
import pandas as pd
import json

# Create an MCP server
mcp = FastMCP("Red Dwarf Polis Analysis")

@mcp.tool()
async def analyze_polis_conversation(polis_id: str) -> str:
    """
    Analyzes a Polis conversation using the Agora pipeline.
    
    Args:
        polis_id: The Polis conversation ID (e.g., "r2dfw8eambusb8buvecjt")
    """
    try:
        # Load data from Polis URL with cache disabled for stability
        loader = Loader(polis_id=polis_id, is_cache_enabled=False)
        
        # Process statements
        _, _, mod_out_statement_ids, meta_statement_ids = process_statements(
            statement_data=loader.comments_data
        )
        
        # Build statement text lookup
        stmt_text = {}
        for c in loader.comments_data:
            sid = c.get("tid", c.get("statement_id"))
            stmt_text[sid] = c.get("txt", "")
            
        # Run Agora Pipeline
        result = run_pipeline(
            votes=loader.votes_data,
            mod_out_statement_ids=mod_out_statement_ids,
            meta_statement_ids=meta_statement_ids,
            random_state=42,
        )
        
        # Format results
        output = []
        output.append(f"Analysis for Polis ID: {polis_id}")
        output.append(f"Participants: {len(result.participants_df)} ({len(result.participants_df[result.participants_df['to_cluster']])} clustered)")
        output.append(f"Groups: {len(result.ranked_repness)}")
        
        # Representative Statements
        output.append("\n### Representative Statements by Group")
        for gid in sorted(result.ranked_repness.keys()):
            output.append(f"\n#### Group {gid}")
            for s in result.ranked_repness[gid]:
                if s.selected:
                    direction = "Agree" if s.repful_for == "agree" else "Disagree"
                    text = stmt_text.get(s.statement_id, "Unknown")
                    output.append(f"- [{direction}] {text} (Effect: {s.effect_size:.4f})")
                    
        # Consensus Statements
        output.append("\n### Consensus Statements")
        output.append("\n#### Agree")
        for s in result.ranked_consensus.agree:
            if s.selected:
                text = stmt_text.get(s.statement_id, "Unknown")
                output.append(f"- {text} (Effect: {s.effect_size:.4f})")
                
        output.append("\n#### Disagree")
        for s in result.ranked_consensus.disagree:
            if s.selected:
                text = stmt_text.get(s.statement_id, "Unknown")
                output.append(f"- {text} (Effect: {s.effect_size:.4f})")
                
        return "\n".join(output)
        
    except Exception as e:
        return f"Error analyzing conversation: {str(e)}"

@mcp.tool()
async def analyze_polis_files(votes_path: str, comments_path: str) -> str:
    """
    Analyzes Polis data from local JSON files.
    
    Args:
        votes_path: Path to the votes JSON file.
        comments_path: Path to the comments JSON file.
    """
    try:
        # Load data from local files
        loader = Loader(filepaths=[votes_path, comments_path])
        
        # Process statements
        _, _, mod_out_statement_ids, meta_statement_ids = process_statements(
            statement_data=loader.comments_data
        )
        
        # Build statement text lookup
        stmt_text = {}
        for c in loader.comments_data:
            sid = c.get("tid", c.get("statement_id"))
            stmt_text[sid] = c.get("txt", "")
            
        # Run Agora Pipeline
        result = run_pipeline(
            votes=loader.votes_data,
            mod_out_statement_ids=mod_out_statement_ids,
            meta_statement_ids=meta_statement_ids,
            random_state=42,
        )
        
        # Format results (same as above)
        output = []
        output.append("Analysis from local files")
        output.append(f"Participants: {len(result.participants_df)} ({len(result.participants_df[result.participants_df['to_cluster']])} clustered)")
        output.append(f"Groups: {len(result.ranked_repness)}")
        
        # Representative Statements
        output.append("\n### Representative Statements by Group")
        for gid in sorted(result.ranked_repness.keys()):
            output.append(f"\n#### Group {gid}")
            for s in result.ranked_repness[gid]:
                if s.selected:
                    direction = "Agree" if s.repful_for == "agree" else "Disagree"
                    text = stmt_text.get(s.statement_id, "Unknown")
                    output.append(f"- [{direction}] {text} (Effect: {s.effect_size:.4f})")
                    
        # Consensus Statements
        output.append("\n### Consensus Statements")
        output.append("\n#### Agree")
        for s in result.ranked_consensus.agree:
            if s.selected:
                text = stmt_text.get(s.statement_id, "Unknown")
                output.append(f"- {text} (Effect: {s.effect_size:.4f})")
                
        output.append("\n#### Disagree")
        for s in result.ranked_consensus.disagree:
            if s.selected:
                text = stmt_text.get(s.statement_id, "Unknown")
                output.append(f"- {text} (Effect: {s.effect_size:.4f})")
                
        return "\n".join(output)
        
    except Exception as e:
        return f"Error analyzing files: {str(e)}"

if __name__ == "__main__":
    mcp.run()
