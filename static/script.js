// --- UNIFIED SEARCH AND FILTER FUNCTION ---
function filterAndSearch() {
    const cards = document.querySelectorAll('.product-card');

    // 1. GET SEARCH TEXT
    const searchInput = document.getElementById('searchInput').value.toLowerCase().trim();

    // 2. GET SIDEBAR FILTERS
    const selectedCategory = document.querySelector('input[name="category"]:checked').value;
    const selectedRate = document.getElementById('rateFilter').value;
    const selectedLocation = document.getElementById('locationFilter').value;
    const isAvailableNow = document.getElementById('availableNow').checked; 
    // NOTE: For 'isAvailableNow', we assume all demo cards are available for now.

    // 3. Loop through all product cards and check all filter conditions
    cards.forEach(card => {
        const cardCategory = card.getAttribute('data-category');
        const cardRateGroup = card.getAttribute('data-rate'); 
        const cardLocationGroup = card.getAttribute('data-location');
        const cardName = card.getAttribute('data-name').toLowerCase();
        
        // --- A. SEARCH TEXT MATCH ---
        const textMatch = (
            cardName.includes(searchInput) || 
            searchInput === "" 
        );
        
        // --- B. CATEGORY MATCH ---
        const categoryMatch = (
            selectedCategory === 'all' || 
            cardCategory === selectedCategory
        );

        // --- C. RATE MATCH ---
        const rateMatch = (
            selectedRate === 'all' || 
            cardRateGroup === selectedRate
        );

        // --- D. LOCATION MATCH ---
        const locationMatch = (
            selectedLocation === 'all' || 
            cardLocationGroup === selectedLocation
        );

        // --- E. AVAILABILITY MATCH (Optional: Can be implemented later with a 'data-available' attribute) ---
        // For now, if 'Available Now' is checked, we assume all current cards match.
        const availabilityMatch = isAvailableNow ? true : true; 

        // FINAL DECISION: Show card only if ALL conditions are true
        if (textMatch && categoryMatch && rateMatch && locationMatch && availabilityMatch) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

// Attach the filterAndSearch function to all interactive elements
document.addEventListener('DOMContentLoaded', () => {
    // Attach to sidebar button
    document.querySelector('#sidebar-filters button').onclick = filterAndSearch;
    
    // Attach to search bar and dropdown changes
    document.getElementById('searchInput').onkeyup = filterAndSearch;
    document.querySelectorAll('#sidebar-filters select, #sidebar-filters input[type="radio"], #sidebar-filters input[type="checkbox"]').forEach(element => {
        element.addEventListener('change', filterAndSearch);
    });

    // Run once on load to initialize filters
    filterAndSearch();
});