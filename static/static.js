$(document).ready(function () {
   // Send message when Send button is clicked
    $("#sendMessage").click(function () {
        sendMessage();
    });

    // Send message when Enter key is pressed
    $("#userMessage").keypress(function (event) {

        if (event.which === 13) {
            sendMessage();
        }
    });

    $("#uploadPdf").click(function () {
        uploadFiles();
    });

    $("#clearChat").click(function () {
        clearChat();
    });

    function showThinking() {
        $("#thinkingIndicator").show();
    }

    function hideThinking() {
        $("#thinkingIndicator").hide();
    }


    function sendMessage(){
        let message = $("#userMessage").val().trim();

        if(message === ""){
            return "enter message"
        }

        // Display user message
        $("#chatMessages").append(
            $("<div>").addClass("user-message").text(message)
        );

        // Clear input field
        $("#userMessage").val("");

        scrollToBottom();
        callChatAPI(message);
    }

    function callChatAPI(message) {
          
        let selectedModel = $("#aiModel").val()
    
         $.ajax({
            url: "/chat",
            type: "POST",
            contentType: "application/json",
            data: JSON.stringify({
                message: message,
                model: selectedModel,
                pdf_mode:  $("#pdfMode").is(":checked")
            }),
            beforeSend: function () {
                showThinking();
            },
            success: function (response) {
                hideThinking();
                // Display AI response
                $("#chatMessages").append(
                    $("<div>")
                        .addClass("bot-message")
                        .text(response.message)
                );
                scrollToBottom();
            },

            error: function (xhr) {
                hideThinking();
                let errorMessage =
                    xhr.responseJSON?.error || "Something went wrong.";

                $("#chatMessages").append(
                    $("<div>")
                        .addClass("bot-message")
                        .text(errorMessage)
                );
                scrollToBottom();
            }
    })
    }

    // Scroll chat window to bottom
    function scrollToBottom() {
        let chatBox = $("#chatMessages");
        chatBox.scrollTop(chatBox[0].scrollHeight);
    }

    function uploadFiles() {
        let pdfFile = $("#pdfFile")[0].files[0];
        if (!pdfFile) {
            $("#pdfStatus").text("Please select a PDF file.");
            return;
        }

        let formData = new FormData();
        formData.append("pdf", pdfFile);
        $("#uploadPdf").prop("disabled", true).text("Uploading...");

        $.ajax({
            url: "/upload-pdf",
            type: "POST",
            data: formData,
            processData: false,
            contentType: false,
            success: function (response) {
                $("#pdfStatus").text(
                    "Uploaded: " + response.filename
                );
                $("#pdfStatus").removeClass("text-danger")
                    .addClass("text-success");
            },
            error: function (xhr) {
                let errorMessage = "PDF upload failed.";
                if (xhr.responseJSON && xhr.responseJSON.error) {
                    errorMessage = xhr.responseJSON.error;
                }
                $("#pdfStatus").text(errorMessage)
                    .removeClass("text-success")
                    .addClass("text-danger");
            },
            complete: function () {
                $("#uploadPdf").prop("disabled", false)
                    .text("Upload");
            }
        });
    }

    function clearChat(){
        $.ajax({

            url: "/clear",
            type: "POST",
            success: function () {
                $("#chatMessages").empty();
                $("#chatMessages").append(
                    $("<div>")
                        .addClass("bot-message")
                        .text("Hello! How can I help you today?")
                );
            }
        });
    }

})