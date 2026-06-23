const { createApp } = Vue
createApp({
    data() {
        return {
            activeTab: 'champions',
            synergies: [],
            team: [],
            searchQuery: '',
            allChampions: [],
            recommendations: null,
            isLoading: false,
            isInitialLoading: true,
            error: null,
            componentsData: [
                { name: 'B.F. Sword', img: 'bf_sword.png' },
                { name: 'Recurve Bow', img: 'recurve_bow.png' },
                { name: 'Needlessly Large Rod', img: 'needlessly_large_rod.png' },
                { name: 'Tear of the Goddess', img: 'tear_of_the_goddess.png' },
                { name: 'Chain Vest', img: 'chain_vest.png' },
                { name: 'Negatron Cloak', img: 'negatron_cloak.png' },
                { name: "Giant's Belt", img: 'giants_belt.png' },
                { name: 'Sparring Gloves', img: 'sparring_gloves.png' }
            ],
            inventory: [],
            itemRecommendations: [],
            isItemsLoading: false
        }
    },
    computed: {
        filteredChampionsByCost() {
            const groups = { 1: [], 2: [], 3: [], 4: [], 5: [] };
            const lowerQuery = this.searchQuery.toLowerCase();
            
            for (const champ of this.allChampions) {
                if (champ.name.toLowerCase().includes(lowerQuery)) {
                    const cost = champ.cost || 1;
                    if (groups[cost]) {
                        groups[cost].push(champ);
                    }
                }
            }
            return groups;
        },
        sortedSynergies() {
            return [...this.synergies].sort((a, b) => {
                const aActive = a.breakpoints && a.current >= a.breakpoints[0];
                const bActive = b.breakpoints && b.current >= b.breakpoints[0];
                
                if (aActive && !bActive) return -1;
                if (!aActive && bActive) return 1;
                if (b.current !== a.current) return b.current - a.current;
                
                return a.trait.localeCompare(b.trait);
            });
        }
    },
    methods: {
        async fetchChampionsFromDB() {
            try {
                const response = await fetch('http://localhost:8000/champions');
                if (!response.ok) throw new Error("Nie udało się pobrać listy postaci.");
                this.allChampions = await response.json();
            } catch (err) {
                this.error = "Błąd inicjalizacji: Nie można pobrać słownika postaci z bazy.";
                console.error(err);
            } finally {
                this.isInitialLoading = false;
            }
        },
        async addToTeam(champ) {
            if (this.team.length < 10 && !this.team.find(c => c.name === champ.name)) {
                this.team.push(champ);
                await this.updateTeamStats();
                await this.fetchItemRecommendations();
            }
        },
        addChampionByName(champName) {
            const champ = this.allChampions.find(c => c.name === champName);
            if (champ) this.addToTeam(champ);
        },
        getChampionTraits(champName) {
            const champ = this.allChampions.find(c => c.name === champName);
            return champ && champ.traits ? champ.traits.join(', ') : '';
        },
        async removeFromTeam(index) {
            this.team.splice(index, 1);
            await this.updateTeamStats();
            await this.fetchItemRecommendations();
        },
        addComponent(comp) {
            this.inventory.push(comp);
            this.fetchItemRecommendations();
        },
        removeComponent(index) {
            this.inventory.splice(index, 1);
            this.fetchItemRecommendations();
        },
        async fetchItemRecommendations() {
            if (this.team.length === 0 || this.inventory.length === 0) {
                this.itemRecommendations = [];
                return;
            }

            this.isItemsLoading = true;
            try {
                const params = new URLSearchParams();
                this.team.forEach(c => params.append('champions', c.name));
                this.inventory.forEach(comp => params.append('components', comp));

                const response = await fetch(`http://localhost:8000/items/?${params.toString()}`);
                if (!response.ok) throw new Error("Błąd podczas pobierania przedmiotów");
                
                const data = await response.json();
                this.itemRecommendations = data.recommendations || [];
            } catch (err) {
                console.error(err);
            } finally {
                this.isItemsLoading = false;
            }
        },
        getComponentImg(compName) {
            const comp = this.componentsData.find(c => c.name === compName);
            return comp ? comp.img : '';
        },
        getCostColor(cost) {
            const colors = {
                1: '#909090',
                2: '#28A745',
                3: '#1907b6',
                4: '#ba42c1',
                5: '#c8a900'
            };
            return colors[cost] || 'white';
        },
        async getRecommendations() {
            if (this.team.length === 0) return;
            
            this.isLoading = true;
            this.error = null;
            this.recommendations = null;
            
            try {
                const params = new URLSearchParams();
                this.team.forEach(champ => params.append('champions', champ.name));
                
                const response = await fetch(`http://localhost:8000/comp/?${params.toString()}`);
                if (!response.ok) throw new Error("Błąd podczas pobierania danych");
                const data = await response.json();
                if (data.recommendations) {
                    this.recommendations = data.recommendations;
                } else {
                    this.error = "API zwróciło pustą odpowiedź.";
                }
            } catch (err) {
                this.error = "Błąd połączenia z backendem.";
                console.error(err);
            } finally {
                this.isLoading = false;
            }
        },
        async updateTeamStats() {
            if (this.team.length === 0) {
                this.synergies = [];
                return;
            }
            const params = new URLSearchParams();
            this.team.forEach(c => params.append('champions', c.name)); 
            
            try {
                const res = await fetch(`http://localhost:8000/comp/team?${params.toString()}`);
                if (!res.ok) throw new Error("Błąd API");
                this.synergies = await res.json();
            } catch (err) {
                console.error("Błąd pobierania synergii:", err);
            }
        }
    },
    mounted() {
        this.fetchChampionsFromDB();
    },
}).mount('#app')