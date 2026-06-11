const API = "http://127.0.0.1:8000";

async function loadMembers() {

    const response = await fetch(API + "/members");

    const members = await response.json();

    const container = document.getElementById("members");

    container.innerHTML = "";

    let online = 0;
    let offline = 0;

    members.forEach(member => {

        if(member.available){

            online++;

        }

        else{

            offline++;

        }

        container.innerHTML += `

        <div class="card">

            <div class="left">

                <img src="${member.image}" alt="">

                <div class="info">

                    <h3>${member.name}</h3>

                    <p>${member.role}</p>

                </div>

            </div>

            <div>

                <span class="status ${member.available ? "online":"offline"}">

                ${member.available ? "🟢 ONLINE":"🔴 OFFLINE"}

                </span>

                <br>

                <input

                class="toggle"

                type="checkbox"

                ${member.available ? "checked":""}

                onchange="toggleMember(${member.id})"

                >

            </div>

        </div>

        `;

    });

    document.getElementById("total").innerText = members.length;

    document.getElementById("online").innerText = online;

    document.getElementById("offline").innerText = offline;

}

async function toggleMember(id){

    await fetch(API + "/toggle/" + id,{
        method:"POST"
    });

    loadMembers();

}

document.getElementById("search").addEventListener("keyup",function(){

    const value=this.value.toLowerCase();

    const cards=document.querySelectorAll(".card");

    cards.forEach(card=>{

        if(card.innerText.toLowerCase().includes(value)){

            card.style.display="flex";

        }

        else{

            card.style.display="none";

        }

    });

});

loadMembers();