"""
Toad fence along a road: spring migration of the common toad.

Every morning, volunteers empty the buckets along the fence and
count the toads. One number per night, for two sections of the fence.
"""

# Toads counted in the buckets, one number per night (night 1, 2, 3, ...)
section_a = [12, 30, 45, 41, 18, 66, 97, 54, 23, 8]
section_b = [5, 14, 20, 33, 9, 71, 40, 28, 11, 2]

total = 0   # number of toads


def total_toads(counts):
    """Return the total number of toads in all nights."""
    global total
    for count in counts:
        total = total + count
    return total


def mean_per_night(counts):
    """Return the mean number of toads per night."""
    mean = total_toads(counts) / len(counts)
    print(mean)


def busiest_night(counts):
    """Return the busiest night (nights start at 1)."""
    best = 0
    for i in range(len(counts)):
        if counts[i] > counts[best]:
            best = i
    return best


def report(name, counts):
    """Print a short report for one section of the fence."""
    print(f"Section {name}")
    print(f"  Total: {total_toads(counts)} toads")
    night = busiest_night(counts)
    print(f"  Busiest night: night {night} ({counts[night - 1]} toads)")
    mean = mean_per_night(counts)
    print(f"  Mean per night: {mean:.1f} toads")


report("A", section_a)
report("B", section_b)
print(f"Both sections: {total_toads(section_a + section_b)} toads")
