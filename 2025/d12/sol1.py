def solve():
    shapes = {}
    queries = []
    
    current_shape_id = None
    current_shape_rows = []
    
    try:
        with open('input.txt', 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return

    for line in lines:
        if ':' in line:
            head, rest = line.split(':', 1)
            if 'x' in head:
                dims, counts = line.split(':')
                w, h = map(int, dims.split('x'))
                counts = list(map(int, counts.strip().split()))
                queries.append((w, h, counts))
            else:
                if current_shape_id is not None:
                    shapes[current_shape_id] = current_shape_rows
                current_shape_id = int(head)
                current_shape_rows = []
        else:
            if current_shape_id is not None:
                current_shape_rows.append(line)
    
    if current_shape_id is not None:
        shapes[current_shape_id] = current_shape_rows

    parsed_shapes = {}
    for sid, rows in shapes.items():
        coords = set()
        for r, row in enumerate(rows):
            for c, char in enumerate(row):
                if char == '#':
                    coords.add((r, c))
        parsed_shapes[sid] = coords

    def get_variants(coords):
        variants = []
        curr = coords
        for _ in range(4):
            variants.append(curr)
            curr = set((c, -r) for r, c in curr)
        
        curr = set((r, -c) for r, c in coords)
        for _ in range(4):
            variants.append(curr)
            curr = set((c, -r) for r, c in curr)
            
        unique_variants = []
        seen_sigs = set()
        
        for v in variants:
            if not v: continue
            min_r = min(r for r, c in v)
            min_c = min(c for r, c in v)
            norm = frozenset((r - min_r, c - min_c) for r, c in v)
            if norm not in seen_sigs:
                seen_sigs.add(norm)
                unique_variants.append(sorted(list(norm)))
        return unique_variants

    precomputed_variants = {sid: get_variants(coords) for sid, coords in parsed_shapes.items()}

    valid_regions = 0

    for W, H, counts in queries:
        pieces = []
        for sid, count in enumerate(counts):
            for _ in range(count):
                pieces.append(sid)
        
        if not pieces:
            valid_regions += 1
            continue

        piece_masks = {}
        
        unique_needed = set(pieces)
        
        possible = True
        for sid in unique_needed:
            masks = []
            variants = precomputed_variants[sid]
            for v in variants:
                v_h = max(r for r, c in v) + 1
                v_w = max(c for r, c in v) + 1
                
                for r in range(H - v_h + 1):
                    for c in range(W - v_w + 1):
                        m = 0
                        for dr, dc in v:
                            m |= 1 << ((r + dr) * W + (c + dc))
                        masks.append(m)
            
            if not masks:
                possible = False
                break
            piece_masks[sid] = masks
        
        if not possible:
            continue

        n_pieces = len(pieces)

        
        found = False

        def backtrack(idx, current_board, last_mask_idx):
            nonlocal found
            if found: return
            if idx == n_pieces:
                found = True
                return

            sid = pieces[idx]
            
            start_i = 0
            if idx > 0 and pieces[idx] == pieces[idx-1]:
                start_i = last_mask_idx + 1
            
            candidates = piece_masks[sid]
            n_candidates = len(candidates)

            
            for i in range(start_i, n_candidates):
                m = candidates[i]
                if not (current_board & m):
                    backtrack(idx + 1, current_board | m, i)
                    if found: return

        backtrack(0, 0, -1)
        
        if found:
            valid_regions += 1

    print(valid_regions)

if __name__ == '__main__':
    solve()