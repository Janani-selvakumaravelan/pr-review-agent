def split_diff_by_file(diff_text: str):
    files = []
    current_file = None
    current_lines = []

    for line in diff_text.splitlines():
        if line.startswith("diff --git"):
            if current_file:
                files.append({
                    "file_path": current_file,
                    "diff": "\n".join(current_lines)
                })
                current_lines = []

            current_file = line.split("b/")[-1]
        else:
            if current_file:
                current_lines.append(line)

    if current_file and current_lines:
        files.append({
            "file_path": current_file,
            "diff": "\n".join(current_lines)
        })

    return files
