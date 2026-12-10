document.addEventListener("DOMContentLoaded", function () {
    // Mobile sidebar toggle
    const menuToggle = document.getElementById("mobile-menu-toggle");
    const sidebar = document.getElementById("app-sidebar");
    const backdrop = document.getElementById("sidebar-backdrop");

    if (menuToggle && sidebar && backdrop) {
        function closeSidebar() {
            sidebar.classList.remove("open");
            backdrop.classList.remove("open");
        }

        menuToggle.addEventListener("click", function () {
            sidebar.classList.toggle("open");
            backdrop.classList.toggle("open");
        });

        backdrop.addEventListener("click", closeSidebar);
    }

    // Accounts page: filter pills
    const accountFilterContainer = document.getElementById("account-type-filters");
    const accountsGrid = document.getElementById("accounts-grid");
    const accountsFilterEmpty = document.getElementById("accounts-filter-empty");

    if (accountFilterContainer && accountsGrid) {
        const filterButtons = accountFilterContainer.querySelectorAll(".filter-pill");
        const accountCards = accountsGrid.querySelectorAll(".account-card");

        filterButtons.forEach(function (btn) {
            btn.addEventListener("click", function () {
                const selected = btn.dataset.filter;
                filterButtons.forEach(function (b) {
                    b.classList.remove("active");
                });
                btn.classList.add("active");

                let visibleCount = 0;
                accountCards.forEach(function (card) {
                    const cardType = card.dataset.accountType || "";
                    const isWalletMatch = selected === "Wallet" && (cardType === "Wallet" || cardType === "Wallet / UPI" || cardType === "Wallet/UPI");
                    const show = selected === "All" || cardType === selected || isWalletMatch;
                    card.classList.toggle("is-hidden", !show);
                    if (show) visibleCount += 1;
                });

                if (accountsFilterEmpty) {
                    accountsFilterEmpty.classList.toggle("is-hidden", visibleCount > 0);
                }
            });
        });
    }

    // Categories page: segmented type selector
    const catTypeSegments = document.getElementById("category-type-segments");
    const catTypeInput = document.getElementById("category-type-input");

    if (catTypeSegments && catTypeInput) {
        const segBtns = catTypeSegments.querySelectorAll(".segment-btn");
        segBtns.forEach(function (btn) {
            btn.addEventListener("click", function () {
                const chosen = btn.dataset.typeOption;
                catTypeInput.value = chosen;
                segBtns.forEach(function (b) {
                    b.classList.toggle("active", b === btn);
                });
            });
        });
    }

    // Categories page: filter tabs
    const catFilterTabs = document.getElementById("category-filter-tabs");
    const catTableBody = document.getElementById("category-table-body");
    const catCountLabel = document.getElementById("category-count-label");
    const catFilterEmpty = document.getElementById("category-filter-empty");

    if (catFilterTabs && catTableBody) {
        const tabBtns = catFilterTabs.querySelectorAll(".segment-btn");
        const catRows = catTableBody.querySelectorAll(".category-row");

        tabBtns.forEach(function (btn) {
            btn.addEventListener("click", function () {
                const filterVal = btn.dataset.filter;
                tabBtns.forEach(function (b) {
                    b.classList.toggle("active", b === btn);
                });

                let visible = 0;
                catRows.forEach(function (row) {
                    const match = filterVal === "All" || row.dataset.categoryType === filterVal;
                    row.classList.toggle("is-hidden", !match);
                    if (match) visible += 1;
                });

                if (catCountLabel) {
                    catCountLabel.textContent = "Showing " + visible + (visible === 1 ? " category" : " categories");
                }
                if (catFilterEmpty && catRows.length > 0) {
                    catFilterEmpty.classList.toggle("is-hidden", visible > 0);
                }
            });
        });
    }

    // Transactions & Edit Transaction: type switching
    const txTypeSegmented = document.getElementById("tx-type-segmented");
    const txTypeInput = document.getElementById("transaction-type");
    const accountCategoryFields = document.getElementById("account-category-fields");
    const transferFields = document.getElementById("transfer-fields");

    function updateTransactionFields(typeValue) {
        if (!accountCategoryFields || !transferFields) return;
        const isTransfer = typeValue === "Transfer";
        accountCategoryFields.classList.toggle("is-hidden", isTransfer);
        transferFields.classList.toggle("is-hidden", !isTransfer);
    }

    if (txTypeSegmented && txTypeInput) {
        const typeButtons = txTypeSegmented.querySelectorAll(".tx-type-btn");
        updateTransactionFields(txTypeInput.value);

        typeButtons.forEach(function (btn) {
            btn.addEventListener("click", function () {
                const chosen = btn.dataset.txType;
                txTypeInput.value = chosen;
                typeButtons.forEach(function (b) {
                    b.classList.toggle("active-primary", b === btn);
                });
                updateTransactionFields(chosen);
            });
        });
    }

    // Default date on Add Transaction form to today if blank
    const txDateInput = document.getElementById("tx-date");
    if (txDateInput && !txDateInput.value) {
        const now = new Date();
        const yyyy = now.getFullYear();
        const mm = String(now.getMonth() + 1).padStart(2, "0");
        const dd = String(now.getDate()).padStart(2, "0");
        txDateInput.value = yyyy + "-" + mm + "-" + dd;
    }

    // Transactions page: client-side search & filters
    const ledgerBody = document.getElementById("ledger-tbody");
    const filterSearch = document.getElementById("filter-search");
    const filterStartDate = document.getElementById("filter-start-date");
    const filterEndDate = document.getElementById("filter-end-date");
    const filterCategory = document.getElementById("filter-category");
    const filterAccount = document.getElementById("filter-account");
    const filterMinAmount = document.getElementById("filter-min-amount");
    const filterMaxAmount = document.getElementById("filter-max-amount");
    const clearFiltersBtn = document.getElementById("clear-filters-btn");
    const txFilterEmpty = document.getElementById("tx-filter-empty");
    const txCountSummary = document.getElementById("tx-count-summary");

    if (ledgerBody) {
        const txRows = ledgerBody.querySelectorAll(".tx-row");
        const totalRows = txRows.length;

        function applyTransactionFilters() {
            const search = (filterSearch ? filterSearch.value : "").trim().toLowerCase();
            const startDate = filterStartDate ? filterStartDate.value : "";
            const endDate = filterEndDate ? filterEndDate.value : "";
            const category = filterCategory ? filterCategory.value : "";
            const account = filterAccount ? filterAccount.value : "";
            const minAmt = filterMinAmount && filterMinAmount.value !== "" ? parseFloat(filterMinAmount.value) : null;
            const maxAmt = filterMaxAmount && filterMaxAmount.value !== "" ? parseFloat(filterMaxAmount.value) : null;

            let visible = 0;

            txRows.forEach(function (row) {
                const desc = row.dataset.description || "";
                const date = row.dataset.date || "";
                const rowCat = row.dataset.category || "";
                const rowAcc = row.dataset.account || "";
                const rowFrom = row.dataset.fromAccount || "";
                const rowTo = row.dataset.toAccount || "";
                const amount = parseFloat(row.dataset.amount || "0");

                let match = true;

                if (search) {
                    const haystack = (desc + " " + rowCat + " " + rowAcc + " " + rowFrom + " " + rowTo).toLowerCase();
                    if (!haystack.includes(search)) match = false;
                }
                if (match && startDate && date < startDate) match = false;
                if (match && endDate && date > endDate) match = false;
                if (match && category && rowCat !== category) match = false;
                if (match && account && rowAcc !== account && rowFrom !== account && rowTo !== account) match = false;
                if (match && minAmt !== null && amount < minAmt) match = false;
                if (match && maxAmt !== null && amount > maxAmt) match = false;

                row.classList.toggle("is-hidden", !match);
                if (match) visible += 1;
            });

            if (txFilterEmpty && totalRows > 0) {
                txFilterEmpty.classList.toggle("is-hidden", visible > 0);
            }
            if (txCountSummary) {
                txCountSummary.textContent = "Showing " + visible + " of " + totalRows + " transactions";
            }
        }

        [filterSearch, filterStartDate, filterEndDate, filterCategory, filterAccount, filterMinAmount, filterMaxAmount].forEach(function (el) {
            if (el) {
                el.addEventListener("input", applyTransactionFilters);
                el.addEventListener("change", applyTransactionFilters);
            }
        });

        if (clearFiltersBtn) {
            clearFiltersBtn.addEventListener("click", function () {
                if (filterSearch) filterSearch.value = "";
                if (filterStartDate) filterStartDate.value = "";
                if (filterEndDate) filterEndDate.value = "";
                if (filterCategory) filterCategory.value = "";
                if (filterAccount) filterAccount.value = "";
                if (filterMinAmount) filterMinAmount.value = "";
                if (filterMaxAmount) filterMaxAmount.value = "";
                applyTransactionFilters();
            });
        }
    }
});
