from .matching import content_similarity

# Detect split lines in the old and new source files based on a similarity threshold and maximum span
# Returns a list of tuples containing the old line index, a tuple of matching new line indices, and the similarity score
def detect_splits(old: list[str], new: list[str], remaining_old: list[int], remaining_new: list[int], threshold: float = 0.72, max_span: int = 8) -> list[tuple[int, tuple[int, ...], float]]:
    
    # Track segments that are available for matching
    available = set(remaining_new)

    # Store all potential split matches before selecting the best ones
    proposals = {}

    # Examine each unmatched original segment
    for old_indices in remaining_old:

        # Skip empty original segments
        if not old[old_indices]:
            continue

        # Try matching the unmatched original segment against sequences of consecutive unmatched updated segments
        for start in remaining_new:

            # Store the indices of the new segments that are being considered for matching
            parts = []

            # Set temporary variable to track the previous similarity score for comparison
            previous = -1.0

            # Extend the sequence up to the maximum allowed span or until the end of the updated content is reached
            for new_indices in range(start, min(start + max_span, len(new))):

                # Stop if the next segment is not available for matching
                if new_indices not in available:
                    break

                # Add the segment to the current sequence
                parts.append(new_indices)

                # Calculate the similarity score between the original segment and the concatenated updated segments
                score = content_similarity(old[old_indices], ''.join(new[j] for j in parts))

                # If the similarity score decreases (ignoring small fluctuations), remove the last segment and stop extending the sequence
                if score < previous - 1e-9:
                    parts.pop()
                    break

                # Update the previous similarity score for the next iteration
                previous = score

            # If the concatenated updated segments' similarity score meets or exceeds the threshold,
            # add the match to the proposals list
            if len(parts) >= 2 and previous >= threshold:
                # proposals = (old line index, tuple of new line indices)
                proposals[(old_indices,)] = [tuple(parts)]
    return proposals

# This function is similar to detect_splits but works in the opposite direction,
# detecting merges of multiple old lines into a single new line.
def detect_merges(old: list[str], new: list[str], remaining_old: list[int], remaining_new: list[int], threshold: float = 0.55, max_span: int = 8) -> dict[tuple[int, ...], list[tuple[int, ...]]]:

    # Track segments that are available for matching
    available = set(remaining_old)

    # Store all potential merge matches before selecting the best ones
    proposals = {}

    # Examine each unmatched updated segment
    for new_indices in remaining_new:

        # Skip empty updated segments
        if not new[new_indices]:
            continue

        # Try matching the unmatched updated segment against sequences of consecutive unmatched original segments
        for start in remaining_old:

            # Store the indices of the original segments that are being considered for matching
            parts = []

            # Set temporary variable to track the previous similarity score for comparison
            previous = -1.0

            # Extend the sequence up to the maximum allowed span or until the end of the original content is reached
            for old_indices in range(start, min(start + max_span, len(old))):

                # Stop if the next segment is not available for matching
                if old_indices not in available:
                    break

                # Add the segment to the current sequence
                parts.append(old_indices)

                # Calculate the similarity score between the concatenated original segments and the updated segment
                score = content_similarity(''.join(old[k] for k in parts), new[new_indices])

                # If the similarity score decreases (ignoring small fluctuations), remove the last segment and stop extending the sequence
                if score < previous - 1e-9:
                    parts.pop()
                    break

                # Update the previous similarity score for the next iteration
                previous = score

            # If the concatenated original segments' similarity score meets or exceeds the threshold,
            # add the match to the proposals list
            if len(parts) >= 2 and previous >= threshold:
                proposals[tuple(parts)] = [(new_indices,)]
    return proposals

def sort_splits(old: list[str], new: list[str], remaining_old: list[int], remaining_new: list[int], threshold: float = 0.55, max_span: int = 8) -> dict[tuple[int, ...], list[tuple[int, ...]]]:
    # Detect splits and merges
    splits = detect_splits(old, new, remaining_old, remaining_new, threshold, max_span)
    merges = detect_merges(old, new, remaining_old, remaining_new, threshold, max_span)

    # Combine the results
    groups = splits | merges

    return groups
