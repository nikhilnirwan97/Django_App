/**
 * POLO CABS - Simple Client-Side Interactivity
 */

document.addEventListener('DOMContentLoaded', function () {
    // 1. Mobile Menu Toggle
    const mobileMenuBtn = document.getElementById('mobileMenuBtn');
    const mainNav = document.getElementById('mainNav');

    if (mobileMenuBtn && mainNav) {
        mobileMenuBtn.addEventListener('click', function () {
            mainNav.classList.toggle('open');
        });
    }

    // 2. Home Page Fare Estimate
    const rideSelect = document.getElementById('rideSelect');
    const distanceInput = document.getElementById('distanceInput');
    const previewFareAmount = document.getElementById('previewFareAmount');

    function updateHomeEstimate() {
        if (!rideSelect || !distanceInput || !previewFareAmount) return;

        const selectedOption = rideSelect.options[rideSelect.selectedIndex];
        if (!selectedOption) return;

        const base = parseFloat(selectedOption.getAttribute('data-base')) || 50;
        const rate = parseFloat(selectedOption.getAttribute('data-rate')) || 12;
        const dist = Math.max(1, parseFloat(distanceInput.value) || 5);

        const total = Math.round(base + (dist * rate));
        previewFareAmount.textContent = `₹${total}`;
    }

    if (rideSelect && distanceInput) {
        rideSelect.addEventListener('change', updateHomeEstimate);
        distanceInput.addEventListener('input', updateHomeEstimate);
        updateHomeEstimate();
    }

    // 3. Ride Detail Page Slider Calculator
    const detailDistanceSlider = document.getElementById('detailDistanceSlider');
    const calcDistanceDisplay = document.getElementById('calcDistanceDisplay');
    const calcDistKm = document.getElementById('calcDistKm');
    const calcDistCost = document.getElementById('calcDistCost');
    const calcTotalCost = document.getElementById('calcTotalCost');

    function updateDetailCalc() {
        if (!detailDistanceSlider || typeof window.POLO_BASE_FARE === 'undefined') return;

        const dist = parseFloat(detailDistanceSlider.value) || 1;
        const base = parseFloat(window.POLO_BASE_FARE) || 50;
        const rate = parseFloat(window.POLO_KM_RATE) || 12;

        const distCost = dist * rate;
        const total = base + distCost;

        if (calcDistanceDisplay) calcDistanceDisplay.textContent = dist.toFixed(1);
        if (calcDistKm) calcDistKm.textContent = dist.toFixed(1);
        if (calcDistCost) calcDistCost.textContent = distCost.toFixed(2);
        if (calcTotalCost) calcTotalCost.textContent = `₹${total.toFixed(2)}`;
    }

    if (detailDistanceSlider) {
        detailDistanceSlider.addEventListener('input', updateDetailCalc);
        updateDetailCalc();
    }

    // 4. Booking Page Live Estimate
    const bookingRideCategory = document.getElementById('bookingRideCategory');
    const bookingDistanceInput = document.getElementById('bookingDistanceInput');
    const bookEstimatePrice = document.getElementById('bookEstimatePrice');

    function updateBookingEstimate() {
        if (!bookingRideCategory || !bookingDistanceInput || !bookEstimatePrice) return;

        const dist = parseFloat(bookingDistanceInput.value) || 5;
        const selectedText = bookingRideCategory.options[bookingRideCategory.selectedIndex]?.text || '';

        let base = 50;
        let rate = 12;

        if (selectedText.includes('Sedan')) { base = 80; rate = 16; }
        else if (selectedText.includes('SUV')) { base = 120; rate = 22; }
        else if (selectedText.includes('Auto')) { base = 30; rate = 10; }
        else if (selectedText.includes('Bike')) { base = 20; rate = 7; }

        const total = Math.round(base + (dist * rate));
        bookEstimatePrice.textContent = `₹${total}`;
    }

    if (bookingRideCategory && bookingDistanceInput) {
        bookingRideCategory.addEventListener('change', updateBookingEstimate);
        bookingDistanceInput.addEventListener('input', updateBookingEstimate);
        updateBookingEstimate();
    }
});
